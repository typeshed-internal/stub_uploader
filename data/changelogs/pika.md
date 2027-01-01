## [1.4.0.20270101](https://pypi.org/project/types-pika/1.4.0.20270101/) (2027-01-01)

* Float: change return types to float | int ([#17574](https://github.com/python/typeshed/pull/17574))

    * [networkx] Include integer results in path lengths and graph metrics

    Path lengths preserve integer weights, including distances returned in
    mappings, tuples and generators. Several metrics also return integer
    zero for degenerate graphs. Update the existing overload assertions
    to reflect the distance types.

    https://github.com/networkx/networkx/blob/networkx-3.7/networkx/algorithms/shortest_paths/weighted.py#L245-L250
    https://github.com/networkx/networkx/blob/networkx-3.7/networkx/algorithms/efficiency_measures.py#L54-L58
    https://github.com/networkx/networkx/blob/networkx-3.7/networkx/algorithms/cluster.py#L536-L539

    * Include integer results in colorsys, turtle, random, sched and asyncio

    Preserve integer coordinates, color components and deadlines. Random.triangular returns low for equal bounds with an explicit mode. A scheduler using an integer clock can return an integer delay.

    https://github.com/python/cpython/blob/3.13/Lib/colorsys.py#L99-L165
    https://github.com/python/cpython/blob/3.13/Lib/turtle.py#L1693
    https://github.com/python/cpython/blob/3.13/Lib/turtle.py#L2813
    https://github.com/python/cpython/blob/3.13/Lib/random.py#L509
    https://github.com/python/cpython/blob/3.13/Lib/sched.py#L103
    https://github.com/python/cpython/blob/3.13/Lib/asyncio/timeouts.py#L47

    * [reportlab] Include integer color components, coordinates and font metrics

    Checked with ReportLab 5.1.3, including unscaled Helvetica metrics and text objects initialized with integer coordinates.

    https://github.com/MrBitBucket/reportlab-mirror/blob/master/src/reportlab/lib/colors.py#L96
    https://github.com/MrBitBucket/reportlab-mirror/blob/master/src/reportlab/lib/pagesizes.py#L70
    https://github.com/MrBitBucket/reportlab-mirror/blob/master/src/reportlab/pdfbase/pdfmetrics.py#L753
    https://github.com/MrBitBucket/reportlab-mirror/blob/master/src/reportlab/pdfgen/textobject.py#L460

    * [pika] Allow blocked_connection_timeout to return an integer

    The setter stores the original value. The socket and stack timeout setters explicitly convert to float.

    https://github.com/pika/pika/blob/1.4.4/pika/connection.py#L178

## [1.4.0.20261227](https://pypi.org/project/types-pika/1.4.0.20261227/) (2026-12-27)

* Use `float | int` instead of `int | float` ([#17499](https://github.com/python/typeshed/pull/17499))

    Enforce flake8-pyi `Y070`

## [1.4.0.20261205](https://pypi.org/project/types-pika/1.4.0.20261205/) (2026-12-05)

* Replace FloatInt with float | int ([#16989](https://github.com/python/typeshed/pull/16989))

## [1.4.0.20261204](https://pypi.org/project/types-pika/1.4.0.20261204/) (2026-12-04)

* Replace all `FloatInt` arguments that have an `int` default ([#16964](https://github.com/python/typeshed/pull/16964))

## [1.4.0.20261122](https://pypi.org/project/types-pika/1.4.0.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [1.4.0.20261118](https://pypi.org/project/types-pika/1.4.0.20261118/) (2026-11-18)

* Mark as obsolete since 1.5.0 ([#16854](https://github.com/python/typeshed/pull/16854))

## [1.4.0.20261008](https://pypi.org/project/types-pika/1.4.0.20261008/) (2026-10-08)

* Enable Ruff `preview` and use human-readable rule names ([#16496](https://github.com/python/typeshed/pull/16496))

## [1.4.0.20260730](https://pypi.org/project/types-pika/1.4.0.20260730/) (2026-07-30)

* Remove extra description from METADATA.toml ([#16109](https://github.com/python/typeshed/pull/16109))

* Fix connection parameter for callbacks ([#16106](https://github.com/python/typeshed/pull/16106))

    The callbacks provided to a connection get passed the connection as \
    first argument. While this was correctly typed as `Self` in the base \
    `Connection` class, the concrete `Connection` class was used in \
    sub-classes. Fixed to use `Self` in sub-classes as well.

## [1.4.0.20260725](https://pypi.org/project/types-pika/1.4.0.20260725/) (2026-07-25)

* Complete merging stubs ([#16081](https://github.com/python/typeshed/pull/16081))

## [1.4.0.20260723](https://pypi.org/project/types-pika/1.4.0.20260723/) (2026-07-23)

* Complete adapters ([#16073](https://github.com/python/typeshed/pull/16073))

## [1.4.0.20260722](https://pypi.org/project/types-pika/1.4.0.20260722/) (2026-07-22)

* Complete adapters.utils ([#16061](https://github.com/python/typeshed/pull/16061))

## 1.4.0.20260712 (2026-07-12)

Avoid class-scope name collisions in stubs ([#15994](https://github.com/python/typeshed/pull/15994))

Class members such as list, type, cursor, Model, and datetime shadow the builtins, classes, or modules referenced by nearby annotations. ty then resolves those annotations to Unknown, which can hide invalid calls in APIs including docker, sqlite3, psycopg2, Markdown, and requests.

Qualify shadowed builtins and use private aliases for colliding imports and classes. This removes 15 stdlib and 120 third-party collision diagnostics under ty 0.0.58, restores the affected public types, and fixes four existing psycopg2 type assertions.

## 1.4.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 1.4.0.20260510 (2026-05-10)

[pika] Update to 1.4.* ([#15722](https://github.com/python/typeshed/pull/15722))

## 1.3.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 1.3.0.20260502 (2026-05-02)

[pika] BlockingConnection.process_data_events accepts None ([#15690](https://github.com/python/typeshed/pull/15690))

## 1.3.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 1.3.0.20260402 (2026-04-02)

Rename `requires` to `dependencies` in METADATA files ([#15594](https://github.com/python/typeshed/pull/15594))

Update most test/lint dependencies ([#15582](https://github.com/python/typeshed/pull/15582))

Update mypy to 1.20.0 ([#15588](https://github.com/python/typeshed/pull/15588))

## 1.3.0.20250914 (2025-09-14)

Update mypy to 1.18.1 ([#14699](https://github.com/python/typeshed/pull/14699))

## 1.3.0.20250822 (2025-08-22)

Add __slots__ to third-party packages using stubdefaulter ([#14619](https://github.com/python/typeshed/pull/14619))

Add missing defaults to third-party stubs ([#14617](https://github.com/python/typeshed/pull/14617))

## 1.3.0.20250809 (2025-08-09)

Fix dunder-method positional-only parameter discrepancies in third-party stubs ([#14529](https://github.com/python/typeshed/pull/14529))

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 1.3.0.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

## 1.3.0.20250401 (2025-04-01)

Improve `pika` ([#13739](https://github.com/python/typeshed/pull/13739))

## 1.3.0.20241203 (2024-12-03)

[pika] Use protocol for _Credentials ([#13159](https://github.com/python/typeshed/pull/13159))

## 1.3.0.20241105 (2024-11-05)

remove unused io-related allowlist entries ([#12955](https://github.com/python/typeshed/pull/12955))

fallout from https://github.com/python/typeshed/pull/12947

fixes https://github.com/python/typeshed/issues/12954

## 1.3.0.20240423 (2024-04-23)

Add precise values for enum members where possible ([#11299](https://github.com/python/typeshed/pull/11299))

Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>
Co-authored-by: Alex Waygood <alex.waygood@gmail.com>

## 1.3.0.20240318 (2024-03-18)

Use `Final = ...` instead of `Final[Literal]` ([#11623](https://github.com/python/typeshed/pull/11623))

## 1.3.0.20240205 (2024-02-05)

A new shade of Black ([#11362](https://github.com/python/typeshed/pull/11362))

## 1.3.0.20240127 (2024-01-27)

Update mypy issue reference to duplicated original issue ([#11320](https://github.com/python/typeshed/pull/11320))

See https://github.com/python/mypy/issues/13975#issuecomment-1912484800

## 1.3.0.20240106 (2024-01-06)

Update typing_extensions imports in third-party stubs ([#11245](https://github.com/python/typeshed/pull/11245))

## 1.3.0.15 (2023-11-24)

Third-party stubs: remove unused `type: ignore`s ([#11063](https://github.com/python/typeshed/pull/11063))

## 1.3.0.14 (2023-11-09)

Bump flake8-pyi to 23.11.0 ([#10997](https://github.com/python/typeshed/pull/10997))

## 1.3.0.13 (2023-08-30)

pika: fix ci ([#10633](https://github.com/python/typeshed/pull/10633))

## 1.3.0.12 (2023-08-16)

Bump `pyright` version ([#10591](https://github.com/python/typeshed/pull/10591))

Release: https://github.com/microsoft/pyright/releases/tag/1.1.323

Fix types-pika to work with the latest pyright version.

---------

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 1.3.0.11 (2023-07-20)

Add an upstream_repository field to METADATA.toml ([#10487](https://github.com/python/typeshed/pull/10487))

Closes: #10478

## 1.3.0.10 (2023-03-29)

Add default values to `pika.spec` ([#9973](https://github.com/python/typeshed/pull/9973))

## 1.3.0.9 (2023-03-27)

Add default values for third-party stubs beginning with 'P' ([#9957](https://github.com/python/typeshed/pull/9957))

## 1.3.0.8 (2023-03-25)

Use of twisted in pika ([#9494](https://github.com/python/typeshed/pull/9494))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 1.3.0.7 (2023-02-28)

Enable running stubtest on more of `types-pika` ([#9826](https://github.com/python/typeshed/pull/9826))

Make aliases for non-imported dependency private

## 1.3.0.6 (2023-02-26)

Improve many `__(a)exit__` annotations ([#9696](https://github.com/python/typeshed/pull/9696))

## 1.3.0.5 (2023-02-21)

Stubtest settings: change `ignore_missing_stub` default to `false` ([#9779](https://github.com/python/typeshed/pull/9779))

If you're reading about this commit from an autogenerated changelog entry, this should have no user-visible impact on how the stubs are interpreted by a type checker; it's just an internal change to how typeshed's tests work.

## 1.3.0.4 (2023-02-15)

Use `typing_extensions.Self` instead of `_typeshed.Self` ([#9702](https://github.com/python/typeshed/pull/9702))

## 1.3.0.3 (2023-02-07)

Bump mypy to 1.0 ([#9684](https://github.com/python/typeshed/pull/9684))

## 1.3.0.2 (2022-12-19)

Annotate more items in pika.channel ([#9385](https://github.com/python/typeshed/pull/9385))

## 1.3.0.1 (2022-12-14)

pika: Make Method generic, annotate DeclareOk ([#9360](https://github.com/python/typeshed/pull/9360))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 1.3.0.0 (2022-12-14)

Distribute our pika stubs under an alternate name ([#9358](https://github.com/python/typeshed/pull/9358))

Cf. #9246

## 1.3.0.0 (2022-11-23)

Disable pika uploads for now ([#9257](https://github.com/python/typeshed/pull/9257))

See #9246.

Further annotate pika ([#9240](https://github.com/python/typeshed/pull/9240))

Mark first argument of `__[get|set|del]attr__` as `str` ([#9245](https://github.com/python/typeshed/pull/9245))

Initial pika stubs ([#9200](https://github.com/python/typeshed/pull/9200))

