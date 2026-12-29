## [7.2.0.20261229](https://pypi.org/project/types-docker/7.2.0.20261229/) (2026-12-29)

* TaskTemplate resources, restart_policy and placement can be None ([#17542](https://github.com/python/typeshed/pull/17542))

    TaskTemplate only stores these options when they are passed, and the
    properties read them back with dict.get().

## [7.2.0.20261219](https://pypi.org/project/types-docker/7.2.0.20261219/) (2026-12-19)

* Run stubtest on docker.transport.sshconn ([#17236](https://github.com/python/typeshed/pull/17236))

## [7.2.0.20261217](https://pypi.org/project/types-docker/7.2.0.20261217/) (2026-12-17)

* Annotate credential store helpers in auth ([#17036](https://github.com/python/typeshed/pull/17036))

    - AuthConfig.creds_store: str | None; cred_helpers: dict[str, str]
    - get_credential_store (method and function): str | None
    - resolve_authconfig (method and function): dict[str, Incomplete] | None
    - AuthConfig.get_all_credentials: dict[str, Incomplete]

## [7.2.0.20261216](https://pypi.org/project/types-docker/7.2.0.20261216/) (2026-12-16)

* Replace FloatInt with float | int ([#17189](https://github.com/python/typeshed/pull/17189))

* Context.TLSConfig can return None ([#16871](https://github.com/python/typeshed/pull/16871))

    Co-authored-by: Claude Opus 5.5 <noreply@anthropic.com>

## [7.2.0.20261204](https://pypi.org/project/types-docker/7.2.0.20261204/) (2026-12-04)

* Replace all `FloatInt` arguments that have an `int` default ([#16964](https://github.com/python/typeshed/pull/16964))

## [7.2.0.20261122](https://pypi.org/project/types-docker/7.2.0.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [7.2.0.20261102](https://pypi.org/project/types-docker/7.2.0.20261102/) (2026-11-02)

* Depend on requests, not types-requests ([#16498](https://github.com/python/typeshed/pull/16498))

## [7.2.0.20261006](https://pypi.org/project/types-docker/7.2.0.20261006/) (2026-10-06)

* Enable Ruff rule RUF036 ([#16477](https://github.com/python/typeshed/pull/16477))

    Co-authored-by: pre-commit-ci[bot] <66853113+pre-commit-ci[bot]@users.noreply.github.com>

## [7.2.0.20260923](https://pypi.org/project/types-docker/7.2.0.20260923/) (2026-09-23)

* Run stubtest on Windows to cover the named pipe transport ([#16422](https://github.com/python/typeshed/pull/16422))

    docker-py installs pywin32 on Windows, so docker.transport.npipeconn
    and docker.transport.npipesocket import there and stubtest reported the
    global allowlist entries for them as unused. Move those entries to the
    linux and darwin allowlists, where the modules fail to import, and add
    win32 to ci-platforms so the npipe stubs are checked against the
    runtime.

## [7.2.0.20260827](https://pypi.org/project/types-docker/7.2.0.20260827/) (2026-08-27)

* Add return type for container labels ([#16272](https://github.com/python/typeshed/pull/16272))

## [7.2.0.20260819](https://pypi.org/project/types-docker/7.2.0.20260819/) (2026-08-19)

* Add return types for node model operations ([#16236](https://github.com/python/typeshed/pull/16236))

## [7.2.0.20260813](https://pypi.org/project/types-docker/7.2.0.20260813/) (2026-08-13)

* Add return types for secret model operations ([#16185](https://github.com/python/typeshed/pull/16185))

## [7.2.0.20260811](https://pypi.org/project/types-docker/7.2.0.20260811/) (2026-08-11)

* Use TypedDict and SupportsGet for kwargs_from_context ([#16132](https://github.com/python/typeshed/pull/16132))

## [7.2.0.20260806](https://pypi.org/project/types-docker/7.2.0.20260806/) (2026-08-06)

* Fix context.Context methods ([#16133](https://github.com/python/typeshed/pull/16133))

## [7.2.0.20260728](https://pypi.org/project/types-docker/7.2.0.20260728/) (2026-07-28)

* Use optional-dependencies for third-party packages ([#16089](https://github.com/python/typeshed/pull/16089))

## [7.2.0.20260724](https://pypi.org/project/types-docker/7.2.0.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## [7.2.0.20260722](https://pypi.org/project/types-docker/7.2.0.20260722/) (2026-07-22)

* Replace *args and **kwargs with explicit parameters ([#16045](https://github.com/python/typeshed/pull/16045))

## [7.2.0.20260720](https://pypi.org/project/types-docker/7.2.0.20260720/) (2026-07-20)

* Update to 7.2.* ([#16029](https://github.com/python/typeshed/pull/16029))

## 7.1.0.20260712 (2026-07-12)

Avoid class-scope name collisions in stubs ([#15994](https://github.com/python/typeshed/pull/15994))

Class members such as list, type, cursor, Model, and datetime shadow the builtins, classes, or modules referenced by nearby annotations. ty then resolves those annotations to Unknown, which can hide invalid calls in APIs including docker, sqlite3, psycopg2, Markdown, and requests.

Qualify shadowed builtins and use private aliases for colliding imports and classes. This removes 15 stdlib and 120 third-party collision diagnostics under ty 0.0.58, restores the affected public types, and fixes four existing psycopg2 type assertions.

## 7.1.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 7.1.0.20260512 (2026-05-12)

[docker] Remove @override decorators ([#15764](https://github.com/python/typeshed/pull/15764))

## 7.1.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 7.1.0.20260409 (2026-04-09)

[docker] Improve type annotations in api.swarm ([#15629](https://github.com/python/typeshed/pull/15629))

## 7.1.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 7.1.0.20260403 (2026-04-03)

[docker] Add missing type annotations in docker.types ([#15566](https://github.com/python/typeshed/pull/15566))

## 7.1.0.20260402 (2026-04-02)

Rename `requires` to `dependencies` in METADATA files ([#15594](https://github.com/python/typeshed/pull/15594))

Update most test/lint dependencies ([#15582](https://github.com/python/typeshed/pull/15582))

Update mypy to 1.20.0 ([#15588](https://github.com/python/typeshed/pull/15588))

## 7.1.0.20260328 (2026-03-28)

[docker] Fix incomplete types in models and add missing method ([#15565](https://github.com/python/typeshed/pull/15565))

## 7.1.0.20260322 (2026-03-22)

Add `@type_check_only` to stub-only private classes in various third-party stubs ([#15535](https://github.com/python/typeshed/pull/15535))

## 7.1.0.20260109 (2026-01-09)

[docker] Fix `Container.attach()` return type ([#15155](https://github.com/python/typeshed/pull/15155))

## 7.1.0.20251202 (2025-12-02)

Fix docker exec types ([#15097](https://github.com/python/typeshed/pull/15097))

[docker-py] Add fallback `exec_start` overload ([#15098](https://github.com/python/typeshed/pull/15098))

## 7.1.0.20251129 (2025-11-29)

[docker-py] Add some missing types ([#15084](https://github.com/python/typeshed/pull/15084))

## 7.1.0.20251127 (2025-11-27)

[docker-py] Fix the type of `Model` and `Collection` `client` attribute ([#15083](https://github.com/python/typeshed/pull/15083))

## 7.1.0.20251125 (2025-11-25)

[docker-py] Fix `Container.top()` return type ([#15067](https://github.com/python/typeshed/pull/15067))

[docker-py] Add `str` type to `named` parameter in `Image.save()` method ([#15068](https://github.com/python/typeshed/pull/15068))

[docker-py] Add some return types to `DockerClient` method ([#15069](https://github.com/python/typeshed/pull/15069))

## 7.1.0.20251009 (2025-10-09)

[docker] Fix some incomplete types ([#14817](https://github.com/python/typeshed/pull/14817))

## 7.1.0.20250916 (2025-09-16)

Fix docker mount source type ([#14726](https://github.com/python/typeshed/pull/14726))

The source of a mount can be None e.g. if the type is tmpfs.
The parse_mount_string also sets source=None in some cases

## 7.1.0.20250907 (2025-09-07)

[docker] Add default value for `detach` parameter of `ContainerCollection.create` ([#14666](https://github.com/python/typeshed/pull/14666))

## 7.1.0.20250822 (2025-08-22)

Add missing defaults to third-party stubs ([#14617](https://github.com/python/typeshed/pull/14617))

## 7.1.0.20250809 (2025-08-09)

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 7.1.0.20250705 (2025-07-05)

[docker] load() accepts bytes streams ([#14366](https://github.com/python/typeshed/pull/14366))

## 7.1.0.20250523 (2025-05-23)

Expand type stubs for Docker container device read/write bps/iops ([#14092](https://github.com/python/typeshed/pull/14092))

## 7.1.0.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

## 7.1.0.20250503 (2025-05-03)

Improve `docker.types` ([#13809](https://github.com/python/typeshed/pull/13809))

Co-authored-by: Avasam <samuel.06@hotmail.com>

## 7.1.0.20250416 (2025-04-16)

Improve `docker.utils` ([#13808](https://github.com/python/typeshed/pull/13808))

## 7.1.0.20241229 (2024-12-29)

Fix missed type hints in docker containers.pyi ([#13136](https://github.com/python/typeshed/pull/13136))

Previously, `Container.exec_run` and `Container.get_archive` missed type hints on `cmd` and `path` arguments, respectively.
Added type hints based on docstring.

## 7.1.0.20240827 (2024-08-27)

[docker-py] Fix 'volumes' argument type hint for 'run' and 'create' functions in containers.pyi ([#12594](https://github.com/python/typeshed/pull/12594))

## 7.1.0.20240821 (2024-08-21)

chunk_size parameter of get_image accepts None ([#12560](https://github.com/python/typeshed/pull/12560))

## 7.1.0.20240806 (2024-08-06)

Bump mypy to 1.11.1 ([#12463](https://github.com/python/typeshed/pull/12463))

## 7.1.0.20240720 (2024-07-20)

[docker] Add restart_policy type annotation to Container model ([#12366](https://github.com/python/typeshed/pull/12366))

## 7.1.0.20240711 (2024-07-11)

[docker] Update ports type annotation ([#12284](https://github.com/python/typeshed/pull/12284))

## 7.1.0.20240703 (2024-07-03)

Specify stream type of Docker logs ([#12214](https://github.com/python/typeshed/pull/12214))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 7.1.0.20240629 (2024-06-29)

Allow users of docker run, create to not give name/version ([#12234](https://github.com/python/typeshed/pull/12234))

## 7.1.0.20240628 (2024-06-28)

Add kwarg types to Docker container run and create ([#12216](https://github.com/python/typeshed/pull/12216))

Add Container wait return type at Docker model layer ([#12217](https://github.com/python/typeshed/pull/12217))

Also, improve type for the API layer. Previously, the type accounted for a 404 response. However, in the 404 case, a `docker.errors.NotFound` exception is raised.

## 7.1.0.20240626 (2024-06-26)

Add more keyword argument types for Docker pull ([#12210](https://github.com/python/typeshed/pull/12210))

Add parameter types to docker.models.images.ImageCollection.build ([#12196](https://github.com/python/typeshed/pull/12196))

Introduce stubs-only module `docker._types`.

Add return types to docker container run ([#12206](https://github.com/python/typeshed/pull/12206))

## 7.1.0.20240625 (2024-06-25)

Add more specific types to Docker network inspect/get equivalent methods ([#12188](https://github.com/python/typeshed/pull/12188))

Add types for container and net_id parameters in docker/api/network ([#12042](https://github.com/python/typeshed/pull/12042))

Add parameter types to docker's NetworkCollection create ([#12190](https://github.com/python/typeshed/pull/12190))

Add more precise types in docker.types.containers ([#12191](https://github.com/python/typeshed/pull/12191))

## 7.1.0.20240624 (2024-06-24)

Use more specific types for Docker create_network ([#12187](https://github.com/python/typeshed/pull/12187))

## 7.1.0.20240621 (2024-06-21)

Add some types for Docker.api.network.NetworkApiMixing.create_network parameters ([#12156](https://github.com/python/typeshed/pull/12156))

See implementation at
https://github.com/docker/docker-py/blob/a3652028b1ead708bd9191efb286f909ba6c2a49/docker/api/network.py#L40

## 7.1.0.20240617 (2024-06-17)

[docker] Add a number of types to docker.models.containers.Container ([#12077](https://github.com/python/typeshed/pull/12077))

## 7.1.0.20240601 (2024-06-01)

[docker] Annotate Container.stop() ([#12052](https://github.com/python/typeshed/pull/12052))

Update docker to 7.1.x ([#12068](https://github.com/python/typeshed/pull/12068))

## 7.0.0.20240529 (2024-05-29)

Add types to docker.models.containers.Container.logs ([#12044](https://github.com/python/typeshed/pull/12044))

## 7.0.0.20240528 (2024-05-28)

Add keyword argument types to `docker.models.containers.Container.wait()` ([#12037](https://github.com/python/typeshed/pull/12037))

## 7.0.0.20240527 (2024-05-27)

Add return type for Docker Container wait ([#12036](https://github.com/python/typeshed/pull/12036))

## 7.0.0.20240524 (2024-05-24)

Add types to parameters for Docker Network.disconnect ([#12007](https://github.com/python/typeshed/pull/12007))

## 7.0.0.20240523 (2024-05-23)

Add types for Docker client from_env kwargs ([#11989](https://github.com/python/typeshed/pull/11989))

## 7.0.0.20240519 (2024-05-19)

Fix type of Docker BuildError.build_log ([#11917](https://github.com/python/typeshed/pull/11917))

In working this out I also had a go at changing the json_stream
functions used to create every BuildError in docker-py.

There are two `BuildError`s raised in docker-py, both in
https://github.com/docker/docker-py/blob/b6464dbed92b14b2c61d5ee49805fce041a3e083/docker/models/images.py#L304-L315

```python
result_stream, internal_stream = itertools.tee(json_stream(resp))
for chunk in internal_stream:
    if 'error' in chunk:
        raise BuildError(chunk['error'], result_stream)
    if 'stream' in chunk:
        match = re.search(
            r'(^Successfully built |sha256:)([0-9a-f]+)$',
            chunk['stream']
        )
        if match:
            image_id = match.group(2)
    last_event = chunk
if image_id:
    return (self.get(image_id), result_stream)
raise BuildError(last_event or 'Unknown', result_stream)
```

## 7.0.0.20240515 (2024-05-15)

Add a number of types to docker.models.containers ([#11912](https://github.com/python/typeshed/pull/11912))

## 7.0.0.20240513 (2024-05-13)

Add many types to docker.api.container ([#11911](https://github.com/python/typeshed/pull/11911))

Add types to all "container" parameters in docker.api.container ([#11908](https://github.com/python/typeshed/pull/11908))

Add remaining parameter types to docker.api.container logs ([#11907](https://github.com/python/typeshed/pull/11907))

Add return type to Docker Container.logs ([#11888](https://github.com/python/typeshed/pull/11888))

Add return type for Docker container start ([#11905](https://github.com/python/typeshed/pull/11905))

Fix "tail" parameter type for Docker container logs ([#11906](https://github.com/python/typeshed/pull/11906))

Allow Image type for docker container run image parameter ([#11900](https://github.com/python/typeshed/pull/11900))

## 7.0.0.20240511 (2024-05-11)

Add some types to Docker ContainerCollection parameters ([#11857](https://github.com/python/typeshed/pull/11857))

## 7.0.0.20240507 (2024-05-07)

Add return type to Docker Container.stop ([#11869](https://github.com/python/typeshed/pull/11869))

We can see at
https://github.com/docker/docker-py/blob/b6464dbed92b14b2c61d5ee49805fce041a3e083/docker/models/containers.py#L452
that this returns the return value of `self.client.api.stop`.

We can see at
https://github.com/docker/docker-py/blob/b6464dbed92b14b2c61d5ee49805fce041a3e083/docker/api/container.py#L1187
that this returns None.

Add return type to Docker Container.remove ([#11868](https://github.com/python/typeshed/pull/11868))

## 7.0.0.20240506 (2024-05-06)

Improve types in docker models ([#11859](https://github.com/python/typeshed/pull/11859))

## 7.0.0.20240503 (2024-05-03)

[docker-py] Add return type for building a Docker image ([#11851](https://github.com/python/typeshed/pull/11851))

## 7.0.0.20240501 (2024-05-01)

 Improve docker api types ([#11846](https://github.com/python/typeshed/pull/11846))

## 7.0.0.20240430 (2024-04-30)

Add types to docker/context ([#11818](https://github.com/python/typeshed/pull/11818))

## 7.0.0.20240424 (2024-04-24)

Fully type docker/api/build ([#11789](https://github.com/python/typeshed/pull/11789))

## 7.0.0.20240413 (2024-04-13)

Add docker-py stubs ([#11749](https://github.com/python/typeshed/pull/11749))

