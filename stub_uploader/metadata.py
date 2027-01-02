from __future__ import annotations

import functools
import graphlib
import os
import re
import tarfile
import tempfile
import tomllib
import urllib.parse
from collections.abc import Generator, Iterable
from dataclasses import dataclass
from glob import glob
from pathlib import Path
from typing import Any, LiteralString

import requests
from packaging.requirements import Requirement
from packaging.specifiers import InvalidSpecifier, Specifier, SpecifierSet
from packaging.version import InvalidVersion, Version

from .const import (
    EXTERNAL_REQ_ALLOWLIST,
    EXTERNAL_RUNTIME_REQ_MAP,
    META,
    THIRD_PARTY_NAMESPACE,
    TYPES_PREFIX,
    UPLOADED_PATH,
)
from .pypi import DOWNLOAD_TIMEOUT, pypi_get


class InvalidRequires(Exception):
    pass


@dataclass(frozen=True)
class Dependency:
    """A wrapper around packaging.requirements.Requirement with additional information."""

    requirement: Requirement
    is_typeshed_pkg: bool

    def __post_init__(self) -> None:
        if self.is_typeshed_pkg and not self.canonical_name.startswith(TYPES_PREFIX):
            raise InvalidRequires(
                f"Expected dependency {self} to start with {TYPES_PREFIX}"
            )
        elif not self.is_typeshed_pkg and self.canonical_name.startswith(TYPES_PREFIX):
            raise InvalidRequires(
                f"Expected dependency {self} to not start with {TYPES_PREFIX}"
            )

    def __str__(self) -> str:
        return str(self.requirement)

    @property
    def name(self) -> str:
        return self.requirement.name

    @property
    def canonical_name(self) -> str:
        return canonical_name(self.requirement.name)

    @property
    def base_name(self) -> str:
        if self.is_typeshed_pkg:
            return strip_types_prefix(self.name)
        return self.name


class Metadata:
    def __init__(
        self, distribution: str, data: dict[str, object], typeshed_pkgs: set[str]
    ):
        assert not distribution.startswith(TYPES_PREFIX)
        self._alleged_upstream_distribution = distribution
        self.data = data
        self.typeshed_pkgs = typeshed_pkgs

    @property
    def upstream_distribution(self) -> str | None:
        # TODO: add a field to METADATA.toml if the stubs are for a package
        # that does not exist on PyPI
        if self._alleged_upstream_distribution == "gdb":
            return None
        return self._alleged_upstream_distribution

    @property
    def stub_distribution(self) -> str:
        distribution = self.data.get(
            "stub-distribution", TYPES_PREFIX + self._alleged_upstream_distribution
        )
        assert isinstance(distribution, str)
        return distribution

    @property
    def version_spec(self) -> Specifier:
        # The "version" field in METADATA.toml isn't actually a version, it's more
        # like a specifier, e.g. we allow it to contain wildcards.
        version = self.data["version"]
        assert isinstance(version, str)
        if version == "*":
            upstream = self.upstream_distribution
            if upstream is None:
                raise InvalidRequires(
                    "There is no upstream distribution on PyPI for '*'"
                )
            return _wildcard_version_spec(upstream)
        if version[0].isdigit():
            version = f"=={version}"
        spec = Specifier(version)
        assert spec.operator in {"==", "~="}
        return spec

    @property
    def _unvalidated_dependencies(self) -> list[Dependency]:
        return self._create_dependencies("dependencies")

    @property
    def _unvalidated_optional_dependencies(self) -> list[Dependency]:
        return self._create_dependencies("optional-dependencies")

    def _create_dependencies(self, field_name: LiteralString) -> list[Dependency]:
        dependency_names = self.data.get(field_name, [])
        assert isinstance(dependency_names, list)

        def create_dependency(req_s: object) -> Dependency:
            assert isinstance(req_s, str)
            req = Requirement(req_s)
            return Dependency(req, canonical_name(req.name) in self.typeshed_pkgs)

        return [create_dependency(req) for req in dependency_names]

    @functools.cached_property
    def dependencies(self) -> list[Dependency]:
        """All non-optional dependencies."""
        self._validate_dependencies(self._unvalidated_dependencies)
        return self._unvalidated_dependencies

    @functools.cached_property
    def optional_dependencies(self) -> list[Dependency]:
        """All optional dependencies."""
        self._validate_dependencies(self._unvalidated_optional_dependencies)
        return self._unvalidated_optional_dependencies

    def _validate_dependencies(self, dependencies: list[Dependency]) -> None:
        for dep in dependencies:
            if not dep.is_typeshed_pkg:
                verify_external_req(
                    dep.requirement, self.upstream_distribution, self.version_spec
                )

    def validate_dependencies_recursively(self, typeshed_dir: str) -> set[str]:
        # While metadata.dependencies and metadata.optional_dependencies will perform validation on the
        # stub distribution itself, it seems useful to be able to validate the transitive typeshed
        # dependency graph for a stub distribution
        _verified: set[str] = set()

        def _verify(metadata: Metadata) -> None:
            if metadata.stub_distribution in _verified:
                return
            _verified.add(metadata.stub_distribution)

            metadata._validate_dependencies(metadata._unvalidated_dependencies)
            metadata._validate_dependencies(metadata._unvalidated_optional_dependencies)

            # and recursively verify all our internal dependencies as well
            for dep in metadata._unvalidated_dependencies:
                if dep.is_typeshed_pkg:
                    _verify(read_metadata(typeshed_dir, dep.base_name))

        _verify(self)
        return _verified

    @property
    def extra_description(self) -> str:
        description = self.data.get("extra-description", "")
        assert isinstance(description, str)
        return description

    @property
    def obsolete_since(self) -> str | None:
        obsolete = self.data.get("obsolete-since")
        if obsolete is None:
            return None
        assert isinstance(obsolete, dict)
        version = obsolete.get("version")
        assert isinstance(version, str)
        return version

    @property
    def no_longer_updated(self) -> bool:
        updated = self.data.get("no-longer-updated", False)
        assert isinstance(updated, bool)
        return updated

    @property
    def upload(self) -> bool:
        upload = self.data.get("upload", True)
        assert isinstance(upload, bool)
        return upload

    @property
    def partial(self) -> bool:
        partial = self.data.get("partial-stub", False)
        assert isinstance(partial, bool)
        return partial

    @property
    def requires_python(self) -> str | None:
        req = self.data.get("requires-python")
        assert isinstance(req, (str, type(None)))
        verify_requires_python(req)
        return req

    @functools.cached_property
    def upstream_repository(self) -> str | None:
        ts_upstream_repo = self.data.get("upstream-repository")
        if not isinstance(ts_upstream_repo, str):
            # either typeshed doesn't list it for these stubs,
            # or it gives a non-str for the field (bad!)
            return None
        try:
            parsed_url = urllib.parse.urlsplit(ts_upstream_repo)
        except ValueError:
            return None
        if parsed_url.scheme != "https":
            return None
        return ts_upstream_repo


def read_metadata(typeshed_dir: str, distribution: str) -> Metadata:
    """Parse metadata from file."""
    assert not distribution.startswith(TYPES_PREFIX)
    path = os.path.join(typeshed_dir, THIRD_PARTY_NAMESPACE, distribution, META)
    with open(path, "rb") as f:
        data = tomllib.load(f)
    return Metadata(
        distribution=distribution, data=data, typeshed_pkgs=uploaded_packages.read()
    )


def canonical_name(name: str) -> str:
    # https://peps.python.org/pep-0503/#normalized-names
    return re.sub(r"[-_.]+", "-", name).lower()


class _UploadedPackages:
    def __init__(self, file_path: str) -> None:
        self._file_path = file_path
        self._cached: list[str] | None = None

    def read(self) -> set[str]:
        if self._cached is not None:
            return set(map(canonical_name, self._cached))
        with open(self._file_path) as f:
            self._cached = f.read().splitlines()
        return set(map(canonical_name, self._cached))

    def add(self, distribution: str) -> None:
        assert not distribution.startswith(TYPES_PREFIX)
        stub_dist = TYPES_PREFIX + distribution
        if canonical_name(stub_dist) not in self.read():
            with open(self._file_path) as f:
                current = f.read().splitlines()
            current.append(stub_dist)
            current.sort()
            with open(self._file_path, "w") as f:
                f.write("\n".join(current))
            self._cached = None


uploaded_packages = _UploadedPackages(UPLOADED_PATH)


def strip_types_prefix(dependency: str) -> str:
    if not dependency.startswith(TYPES_PREFIX):
        raise ValueError("Expected dependency on a typeshed package")
    return dependency.removeprefix(TYPES_PREFIX)


def validate_pypi_response(resp: requests.Response, req: Requirement) -> None:
    if resp.status_code != 200:
        raise InvalidRequires(
            f"Expected dependency {req} to be accessible on PyPI, but got {resp.status_code}"
        )


def temp_archive_path(sdist_data: dict[str, str], req: Requirement) -> str:
    tmpdir = tempfile.mkdtemp()
    archive_path = Path(tmpdir, sdist_data["filename"])

    resp = pypi_get(sdist_data["url"], stream=True, timeout=DOWNLOAD_TIMEOUT)
    validate_pypi_response(resp, req)
    with open(archive_path, "wb") as file:
        file.write(resp.raw.read())

    with tarfile.open(archive_path) as file_in:
        if hasattr(tarfile, "data_filter"):
            file_in.extraction_filter = tarfile.data_filter
        file_in.extractall(tmpdir)

    return tmpdir


def extract_sdist_requires(
    sdist_data: dict[str, str], req: Requirement
) -> Generator[Requirement]:
    tmpdir = temp_archive_path(sdist_data, req)

    # Only a single folder with "<package-version>.egg-info/requires.txt" in the archive should exist
    # but this supports possible edge-cases and doesn't require knowing any variable name in the path.
    requires_filepath = Path(tmpdir, "*", "*.egg-info", "requires.txt")
    matches = glob(str(requires_filepath))
    for match in matches:
        with open(match) as requires_file:
            lines = requires_file.readlines()
        for line in lines:
            # Skip empty lines and extras
            if line[0] not in {"\n", "["}:
                yield Requirement(line)


def extract_sdist_pyproject_requires(
    sdist_data: dict[str, str], req: Requirement
) -> Generator[Requirement]:
    tmpdir = temp_archive_path(sdist_data, req)

    # Find and process only the first pyproject.toml we come across:
    matches = list(Path(tmpdir).rglob("pyproject.toml"))
    if not matches:
        return
    pyproject = Path(matches[0])
    data = tomllib.loads(pyproject.read_text())

    # --- [dependency-groups] (PEP 735) ---
    groups = data.get("dependency-groups", {})
    if not isinstance(groups, dict):
        return
    for deps in groups.values():
        if not isinstance(deps, list):
            continue
        for dep in deps:
            if isinstance(dep, str):
                yield Requirement(dep)


def get_latest_sdist_data(pypi_data: dict[str, Any]) -> dict[str, Any] | None:
    """Return metadata for the latest sdist entry from PyPI API response."""
    return next(
        (
            url_data
            for url_data in reversed(pypi_data["urls"])
            if url_data["packagetype"] == "sdist"
        ),
        None,
    )


def verify_external_req(
    req: Requirement,
    upstream_distribution: str | None,
    upstream_version_spec: Specifier,
    *,
    _unsafe_ignore_allowlist: bool = False,  # used for tests
) -> None:
    """Verify that a non-typeshed dependency is valid.

    Raise InvalidRequires if the dependency is invalid.
    """

    verify_external_req_in_allowlist(
        req, _unsafe_ignore_allowlist=_unsafe_ignore_allowlist
    )
    verify_external_req_stubs_require_its_runtime(
        req, upstream_distribution, upstream_version_spec
    )


def verify_external_req_in_allowlist(
    req: Requirement,
    *,
    _unsafe_ignore_allowlist: bool = False,  # used for tests
) -> None:
    if req.name not in EXTERNAL_REQ_ALLOWLIST and not _unsafe_ignore_allowlist:
        msg = f"Expected dependency {req.name} to be present in the stub_uploader allowlist"
        if req.name in EXTERNAL_RUNTIME_REQ_MAP.values():
            maybe = next(
                k for k, v in EXTERNAL_RUNTIME_REQ_MAP.items() if v == req.name
            )
            msg += f". Did you mean {maybe}?"
        raise InvalidRequires(msg)


def verify_external_req_stubs_require_its_runtime(
    req: Requirement,
    upstream_distribution: str | None,
    upstream_version_spec: Specifier,
) -> None:
    """Verify that an external stubs package requires its runtime package."""

    if upstream_distribution is None:
        raise InvalidRequires(
            f"There is no upstream distribution on PyPI, so cannot verify {req}"
        )

    data = get_upstream_release_metadata(
        req, upstream_distribution, upstream_version_spec
    )

    if not (
        req.name == upstream_distribution  # Allow `types-foo` to require `foo`
        or runtime_in_upstream_requires(req, data)
        or runtime_in_upstream_sdist_requires(req, data)
        or runtime_in_upstream_group_requires(req, data)
    ):
        runtime_req_name = EXTERNAL_RUNTIME_REQ_MAP.get(req.name, req.name)
        raise InvalidRequires(
            f"Expected dependency {runtime_req_name} to be listed in {upstream_distribution}'s "
            + "requires_dist, the sdist's *.egg-info/requires.txt or pyproject.toml"
        )


@functools.cache
def _wildcard_version_spec(upstream: str) -> Specifier:
    # Versioning and wheel generation read separate Metadata instances in one upload.
    release = latest_upstream_release(Requirement(upstream), upstream, SpecifierSet())
    return Specifier(f"=={release}")


def get_upstream_release_metadata(
    req: Requirement, upstream_distribution: str, upstream_version_spec: Specifier
) -> dict[str, object]:
    """Fetch metadata for the latest supported, non-yanked upstream release."""

    project_url = f"https://pypi.org/pypi/{upstream_distribution}"
    release = urllib.parse.quote(
        latest_upstream_release(req, upstream_distribution, upstream_version_spec),
        safe="",
    )
    resp = pypi_get(f"{project_url}/{release}/json")
    validate_pypi_response(resp, req)
    data: object = resp.json()
    assert isinstance(data, dict)
    return data


def latest_upstream_release(
    req: Requirement,
    upstream_distribution: str,
    upstream_version_spec: Specifier | SpecifierSet,
) -> str:
    project_url = f"https://pypi.org/pypi/{upstream_distribution}"
    resp = pypi_get(f"{project_url}/json")
    validate_pypi_response(resp, req)
    project_data = resp.json()

    candidates: list[tuple[Version, str]] = []
    for release, files in project_data["releases"].items():
        try:
            version = Version(release)
        except InvalidVersion:
            continue
        if upstream_version_spec.contains(
            version, prereleases=bool(upstream_version_spec.prereleases)
        ) and any(not file.get("yanked", False) for file in files):
            candidates.append((version, release))

    if not candidates:
        raise InvalidRequires(
            f"No published, non-yanked release of {upstream_distribution} "
            f"matches {upstream_version_spec}"
        )

    return max(candidates)[1]


def runtime_in_upstream_requires(req: Requirement, data: dict[str, Any]) -> bool:
    """Return whether an external stubs package depends on its runtime package."""

    runtime_req_name = EXTERNAL_RUNTIME_REQ_MAP.get(req.name, req.name)
    runtime_req_canonical_name = canonical_name(runtime_req_name)

    requires_dist = data["info"].get("requires_dist") or []
    return runtime_req_canonical_name in {
        canonical_name(Requirement(r).name) for r in requires_dist
    }


def runtime_in_upstream_sdist_requires(req: Requirement, data: dict[str, Any]) -> bool:
    """Return whether an external stubs package depends on its runtime package."""

    runtime_req_name = EXTERNAL_RUNTIME_REQ_MAP.get(req.name, req.name)
    runtime_req_canonical_name = canonical_name(runtime_req_name)

    sdist_data = get_latest_sdist_data(data)
    if sdist_data is None:
        return False

    return runtime_req_canonical_name in {
        canonical_name(r.name) for r in extract_sdist_requires(sdist_data, req)
    }


# Dependency groups (PEP 735) are not exposed via PyPI JSON or requires_dist.
# The only reliable way to detect them is by inspecting pyproject.toml in the sdist.
def runtime_in_upstream_group_requires(req: Requirement, data: dict[str, Any]) -> bool:
    """Return whether an external stubs package depends on its runtime package."""

    runtime_req_name = EXTERNAL_RUNTIME_REQ_MAP.get(req.name, req.name)
    runtime_req_canonical_name = canonical_name(runtime_req_name)

    sdist_data = get_latest_sdist_data(data)
    if sdist_data is None:
        return False

    return runtime_req_canonical_name in {
        canonical_name(r.name)
        for r in extract_sdist_pyproject_requires(sdist_data, req)
    }


def sort_by_dependency(
    typeshed_dir: str, distributions: Iterable[str]
) -> Generator[str]:
    # Just a simple topological sort. Unlike previous versions of the code, we do not rely
    # on this to perform validation, like requiring the graph to be complete.
    # We only use this to help with edge cases like multiple packages being uploaded
    # for the first time that depend on each other.
    ts: graphlib.TopologicalSorter[str] = graphlib.TopologicalSorter()

    dist_map: dict[str, str] = {}  # maps stub distribution name to directory name
    for dist in os.listdir(os.path.join(typeshed_dir, THIRD_PARTY_NAMESPACE)):
        metadata = read_metadata(typeshed_dir, dist)
        ts.add(
            metadata.stub_distribution,
            # Use _unvalidated_dependencies instead of dependencies_typeshed, in case we're uploading
            # a new package B that depends on another new package A. Sorting topologically means
            # that the A will be in uploaded_packages.txt by the time it comes to verify and
            # upload B.
            *[r.name for r in metadata._unvalidated_dependencies],
        )
        dist_map[metadata.stub_distribution] = dist

    # ts.static_order may contain external dependencies, so we filter them out
    ordered = [
        dist_map[stub_dist] for stub_dist in ts.static_order() if stub_dist in dist_map
    ]

    distributions = set(distributions)
    missing = distributions - set(ordered)
    assert not missing, f"Failed to find distributions {missing}"

    for dist in ordered:
        if dist in distributions:
            yield dist


def verify_requires_python(requires_python: str | None) -> None:
    if requires_python is None:
        return
    try:
        specifier = Specifier(requires_python)
    except InvalidSpecifier as e:
        raise InvalidRequires(
            f"Invalid requires-python specifier: {requires_python}"
        ) from e
    if specifier.operator != ">=":
        raise InvalidRequires(
            f"Expected requires-python to be a '>=' specifier: {requires_python}"
        )
