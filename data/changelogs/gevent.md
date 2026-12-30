## [26.9.0.20261230](https://pypi.org/project/types-gevent/26.9.0.20261230/) (2026-12-30)

* Type DatagramServer payloads as bytes ([#17492](https://github.com/python/typeshed/pull/17492))

    DatagramServer.do_read() returns the data and address from recvfrom() when a datagram is available.

    https://github.com/gevent/gevent/blob/26.9.0/src/gevent/server.py#L241-L248

## [26.9.0.20261226](https://pypi.org/project/types-gevent/26.9.0.20261226/) (2026-12-26)

* Allow None in return types of do_read and monitor_blocking ([#17485](https://github.com/python/typeshed/pull/17485))

* Fix return type of format_run_info ([#17392](https://github.com/python/typeshed/pull/17392))

## [26.9.0.20261220](https://pypi.org/project/types-gevent/26.9.0.20261220/) (2026-12-20)

* Add `__all__` to `gevent.subprocess` ([#17085](https://github.com/python/typeshed/pull/17085))

## [26.9.0.20261216](https://pypi.org/project/types-gevent/26.9.0.20261216/) (2026-12-16)

* Allow False as the Timeout exception ([#17125](https://github.com/python/typeshed/pull/17125))

## [26.9.0.20261204](https://pypi.org/project/types-gevent/26.9.0.20261204/) (2026-12-04)

* Replace all `FloatInt` arguments that have an `int` default ([#16964](https://github.com/python/typeshed/pull/16964))

## [26.9.0.20261128](https://pypi.org/project/types-gevent/26.9.0.20261128/) (2026-11-28)

* Add `__all__` to `gevent.os` ([#16913](https://github.com/python/typeshed/pull/16913))

## [26.9.0.20261122](https://pypi.org/project/types-gevent/26.9.0.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [26.9.0.20261107](https://pypi.org/project/types-gevent/26.9.0.20261107/) (2026-11-07)

* Fix typos in stub comments ([#16715](https://github.com/python/typeshed/pull/16715))

    Co-authored-by: Claude Opus 5 <noreply@anthropic.com>

## [26.9.0.20261006](https://pypi.org/project/types-gevent/26.9.0.20261006/) (2026-10-06)

* Enable Ruff rule RUF036 ([#16477](https://github.com/python/typeshed/pull/16477))

    Co-authored-by: pre-commit-ci[bot] <66853113+pre-commit-ci[bot]@users.noreply.github.com>

## [26.9.0.20260923](https://pypi.org/project/types-gevent/26.9.0.20260923/) (2026-09-23)

* Bump gevent to 26.9.* ([#16406](https://github.com/python/typeshed/pull/16406))

    Release: https://pypi.org/pypi/gevent/26.9.0 \
    Homepage: http://www.gevent.org/ \
    Repository: https://github.com/gevent/gevent \
    Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/gevent \
    Changelog: https://www.gevent.org/changelog.html \
    Diff: https://github.com/gevent/gevent/compare/26.8.0...26.9.0

    Stubsabot analysis of the diff between the two releases:
     - Total lines of Python code added: 254.
     - Total lines of Python code deleted: 8.

    If stubtest fails for this PR:
    - Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
    - Fix stubtest failures in another PR, then close this PR

    Note that you will need to close and re-open the PR in order to trigger CI

    Co-authored-by: stubsabot <>

## [26.8.0.20260811](https://pypi.org/project/types-gevent/26.8.0.20260811/) (2026-08-11)

* Bump to 26.8.* ([#16182](https://github.com/python/typeshed/pull/16182))

## [26.7.0.20260807](https://pypi.org/project/types-gevent/26.7.0.20260807/) (2026-08-07)

* Run Pyrefly on typeshed stubs in CI ([#16155](https://github.com/python/typeshed/pull/16155))

## [26.7.0.20260724](https://pypi.org/project/types-gevent/26.7.0.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

* Bump to 26.7.* ([#16078](https://github.com/python/typeshed/pull/16078))

## [26.5.0.20260721](https://pypi.org/project/types-gevent/26.5.0.20260721/) (2026-07-21)

* Bump gevent to 26.5.* ([#15821](https://github.com/python/typeshed/pull/15821))

    Release: https://pypi.org/pypi/gevent/26.5.0 \
    Homepage: http://www.gevent.org/ \
    Repository: https://github.com/gevent/gevent \
    Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/gevent \
    Changelog: https://www.gevent.org/changelog.html \
    Diff: https://github.com/gevent/gevent/compare/26.4.0...26.5.0

    Stubsabot analysis of the diff between the two releases:
     - Total lines of Python code added: 40139.
     - Total lines of Python code deleted: 7.

    If stubtest fails for this PR:
    - Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
    - Fix stubtest failures in another PR, then close this PR

    Note that you will need to close and re-open the PR in order to trigger CI

    Co-authored-by: stubsabot <>

## 26.4.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 26.4.0.20260512 (2026-05-12)

Remove `selector._EventMask` type alias ([#15771](https://github.com/python/typeshed/pull/15771))

## 26.4.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 26.4.0.20260409 (2026-04-09)

[stubsabot] Bump gevent to 26.4.* ([#15638](https://github.com/python/typeshed/pull/15638))

## 25.9.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 25.9.0.20260402 (2026-04-02)

Rename `requires` to `dependencies` in METADATA files ([#15594](https://github.com/python/typeshed/pull/15594))

Update mypy to 1.20.0 ([#15588](https://github.com/python/typeshed/pull/15588))

## 25.9.0.20260322 (2026-03-22)

Add `@type_check_only` to stub-only private classes in various third-party stubs ([#15535](https://github.com/python/typeshed/pull/15535))

## 25.9.0.20251228 (2025-12-28)

[psutil] Update to 7.2.0 ([#15173](https://github.com/python/typeshed/pull/15173))

## 25.9.0.20251102 (2025-11-02)

[gevent]: Bump gevent to 25.9.* ([#14871](https://github.com/python/typeshed/pull/14871))

## 25.4.0.20250915 (2025-09-15)

Add `@disjoint_base` decorator to the third-party stubs ([#14716](https://github.com/python/typeshed/pull/14716))

## 25.4.0.20250914 (2025-09-14)

Update mypy to 1.18.1 ([#14699](https://github.com/python/typeshed/pull/14699))

## 25.4.0.20250822 (2025-08-22)

Add __slots__ to third-party packages using stubdefaulter ([#14619](https://github.com/python/typeshed/pull/14619))

Add missing defaults to third-party stubs ([#14617](https://github.com/python/typeshed/pull/14617))

## 25.4.0.20250814 (2025-08-14)

Remove a superflous allowlist entry ([#14571](https://github.com/python/typeshed/pull/14571))

## 25.4.0.20250812 (2025-08-12)

gevent: Use a `TypeVarTuple` in `gevent.baseserver.BaseServer` ([#11138](https://github.com/python/typeshed/pull/11138))

## 25.4.0.20250809 (2025-08-09)

Fix dunder-method positional-only parameter discrepancies in third-party stubs ([#14529](https://github.com/python/typeshed/pull/14529))

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 25.4.0.20250801 (2025-08-01)

Split `tool.stubtest.platforms` metadata key ([#13746](https://github.com/python/typeshed/pull/13746))

Co-authored-by: Avasam <samuel.06@hotmail.com>
Co-authored-by: pre-commit-ci[bot] <66853113+pre-commit-ci[bot]@users.noreply.github.com>

## 25.4.0.20250516 (2025-05-16)

gevent: Remove remaining uses of `Incomplete` ([#14072](https://github.com/python/typeshed/pull/14072))

## 25.4.0.20250512 (2025-05-12)

Bump gevent to 25.4.*  ([#13885](https://github.com/python/typeshed/pull/13885))

## 24.11.0.20250401 (2025-04-01)

Add `__all__` part 2 ([#13719](https://github.com/python/typeshed/pull/13719))

---------

Co-authored-by: Avasam <samuel.06@hotmail.com>

## 24.11.0.20250305 (2025-03-05)

Enable Ruff PLE (Pylint Error) ([#13305](https://github.com/python/typeshed/pull/13305))

## 24.11.0.20250304 (2025-03-04)

Enable Ruff PLR (Pylint Refactor) ([#13307](https://github.com/python/typeshed/pull/13307))

## 24.11.0.20241230 (2024-12-30)

fix gevent.select.poll ([#13335](https://github.com/python/typeshed/pull/13335))

fixes #13330

## 24.11.0.20241225 (2024-12-25)

gevent: remove unused allowlist entry ([#13301](https://github.com/python/typeshed/pull/13301))

Fixes #13300

## 24.11.0.20241221 (2024-12-21)

Update to mypy 1.14 ([#13272](https://github.com/python/typeshed/pull/13272))

## 24.11.0.20241122 (2024-11-22)

clean up allowlist for gevent ([#13056](https://github.com/python/typeshed/pull/13056))

## 24.11.0.20241115 (2024-11-15)

Update gevent to 24.11.* ([#13003](https://github.com/python/typeshed/pull/13003))

## 24.10.0.20241012 (2024-10-12)

Bump gevent to 24.10.* ([#12779](https://github.com/python/typeshed/pull/12779))

## 24.2.0.20241003 (2024-10-03)

gevent: remove unused allowlist entry ([#12726](https://github.com/python/typeshed/pull/12726))

## 24.2.0.20240806 (2024-08-06)

Bump mypy to 1.11.1 ([#12463](https://github.com/python/typeshed/pull/12463))

## 24.2.0.20240425 (2024-04-25)

Bump pyright to v1.1.360 ([#11810](https://github.com/python/typeshed/pull/11810))

## 24.2.0.20240315 (2024-03-15)

chore(deps): update pytype and pyright ([#11595](https://github.com/python/typeshed/pull/11595))

## 24.2.0.20240311 (2024-03-11)

Use Python 3.11 for third-party stubtest in CI ([#11562](https://github.com/python/typeshed/pull/11562))

Use PEP 570 syntax in third party stubs ([#11554](https://github.com/python/typeshed/pull/11554))

## 24.2.0.20240310 (2024-03-10)

Bump mypy to 1.9, add to json.encoder, small fixups ([#11549](https://github.com/python/typeshed/pull/11549))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 24.2.0.20240301 (2024-03-01)

Fix invalid noqa comments and poorly formatted type ignores ([#11497](https://github.com/python/typeshed/pull/11497))

## 24.2.0.20240218 (2024-02-18)

[stubsabot] Bump gevent to 24.2.* ([#11425](https://github.com/python/typeshed/pull/11425))

Release: https://pypi.org/pypi/gevent/24.2.1
Homepage: http://www.gevent.org/
Repository: https://github.com/gevent/gevent
Diff: https://github.com/gevent/gevent/compare/23.9.1...24.2.1

Stubsabot analysis of the diff between the two releases:
 - Total lines of Python code added: 4.
 - Total lines of Python code deleted: 4.

## 23.9.0.20240205 (2024-02-05)

A new shade of Black ([#11362](https://github.com/python/typeshed/pull/11362))

## 23.9.0.20240106 (2024-01-06)

Update typing_extensions imports in third-party stubs ([#11245](https://github.com/python/typeshed/pull/11245))

Remove Python 3.7 branches ([#11238](https://github.com/python/typeshed/pull/11238))

## 23.9.0.20240105 (2024-01-05)

Drop support for Python 3.7 ([#11234](https://github.com/python/typeshed/pull/11234))

## 23.9.0.1 (2023-12-11)

gevent: Use `TypeVarTuple` instead of old `ParamSpec` workaround. ([#11129](https://github.com/python/typeshed/pull/11129))

## 23.9.0.0 (2023-12-07)

Add stubs for gevent ([#10527](https://github.com/python/typeshed/pull/10527))

