## [5.1.3.20270101](https://pypi.org/project/types-reportlab/5.1.3.20270101/) (2027-01-01)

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

## [5.1.3.20261229](https://pypi.org/project/types-reportlab/5.1.3.20261229/) (2026-12-29)

* Resolve TODO ([#17536](https://github.com/python/typeshed/pull/17536))

* Allow per-corner radii in Canvas.roundRect ([#17506](https://github.com/python/typeshed/pull/17506))

* support `Collection[int]` in `Table.repeatRows` ([#17516](https://github.com/python/typeshed/pull/17516))

* Fix keyword arguments of `Rect` ([#17539](https://github.com/python/typeshed/pull/17539))

* Accept `ListItem` in `ListFlowable` ([#17545](https://github.com/python/typeshed/pull/17545))

## [5.1.3.20261226](https://pypi.org/project/types-reportlab/5.1.3.20261226/) (2026-12-26)

* Resolve the TODO for `ShadowStyle.dx` and `ShadowStyle.dy` ([#17396](https://github.com/python/typeshed/pull/17396))

* Fix return type of TTFOpenFile ([#17481](https://github.com/python/typeshed/pull/17481))

* Accept a list or tuple in Canvas.setKeywords ([#17490](https://github.com/python/typeshed/pull/17490))

## [5.1.3.20261221](https://pypi.org/project/types-reportlab/5.1.3.20261221/) (2026-12-21)

* reportlab: Allow toColorOrNone(None) without an explicit default ([#17110](https://github.com/python/typeshed/pull/17110))

## [5.1.3.20261220](https://pypi.org/project/types-reportlab/5.1.3.20261220/) (2026-12-20)

* Fix Canvas initialFontName and annotate some canvas helpers ([#17220](https://github.com/python/typeshed/pull/17220))

* Update to 5.1.3 ([#17240](https://github.com/python/typeshed/pull/17240))

## [5.1.0.20261217](https://pypi.org/project/types-reportlab/5.1.0.20261217/) (2026-12-17)

* reportlab: fix return type

    Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

## [5.1.0.20261204](https://pypi.org/project/types-reportlab/5.1.0.20261204/) (2026-12-04)

* Replace all `FloatInt` arguments that have an `int` default ([#16964](https://github.com/python/typeshed/pull/16964))

## [5.1.0.20261122](https://pypi.org/project/types-reportlab/5.1.0.20261122/) (2026-11-22)

* Replace final `FloatInt` instances ([#16887](https://github.com/python/typeshed/pull/16887))

    - `unittest.mock.ThreadingMixin.DEFAULT_TIMEOUT` was marked as final
    by accident.
    - `jenkins.DEFAULT_TIMEOUT` is a sentinel, not `float`.
    - Reportlab landscape and portrait only accept float arguments if they return only float values.

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [5.1.0.20261104](https://pypi.org/project/types-reportlab/5.1.0.20261104/) (2026-11-04)

* Update to 5.1.0 ([#16311](https://github.com/python/typeshed/pull/16311))

## [5.0.0.20261008](https://pypi.org/project/types-reportlab/5.0.0.20261008/) (2026-10-08)

* Enable Ruff `preview` and use human-readable rule names ([#16496](https://github.com/python/typeshed/pull/16496))

## [5.0.0.20261006](https://pypi.org/project/types-reportlab/5.0.0.20261006/) (2026-10-06)

* Update Ruff to 0.16.8 ([#16468](https://github.com/python/typeshed/pull/16468))

## [5.0.0.20260911](https://pypi.org/project/types-reportlab/5.0.0.20260911/) (2026-09-11)

* Bump to 5.0.0 ([#16249](https://github.com/python/typeshed/pull/16249))

## [4.5.1.20260827](https://pypi.org/project/types-reportlab/4.5.1.20260827/) (2026-08-27)

* fixed some typos ([#16273](https://github.com/python/typeshed/pull/16273))

## [4.5.1.20260807](https://pypi.org/project/types-reportlab/4.5.1.20260807/) (2026-08-07)

* Run Pyrefly on typeshed stubs in CI ([#16155](https://github.com/python/typeshed/pull/16155))

## [4.5.1.20260728](https://pypi.org/project/types-reportlab/4.5.1.20260728/) (2026-07-28)

* Use TypedDict with Unpack for BaseDocTemplate kwargs ([#16095](https://github.com/python/typeshed/pull/16095))

## [4.5.1.20260724](https://pypi.org/project/types-reportlab/4.5.1.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 4.5.1.20260712 (2026-07-12)

Avoid class-scope name collisions in stubs ([#15994](https://github.com/python/typeshed/pull/15994))

Class members such as list, type, cursor, Model, and datetime shadow the builtins, classes, or modules referenced by nearby annotations. ty then resolves those annotations to Unknown, which can hide invalid calls in APIs including docker, sqlite3, psycopg2, Markdown, and requests.

Qualify shadowed builtins and use private aliases for colliding imports and classes. This removes 15 stdlib and 120 third-party collision diagnostics under ty 0.0.58, restores the affected public types, and fixes four existing psycopg2 type assertions.

## 4.5.1.20260521 (2026-05-21)

[reportlab] Bump to 4.5.1 ([#15808](https://github.com/python/typeshed/pull/15808))

## 4.5.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 4.5.0.20260509 (2026-05-09)

[reportlab] Update to 4.5.0 ([#15697](https://github.com/python/typeshed/pull/15697))

## 4.4.10.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 4.4.10.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 4.4.10.20260402 (2026-04-02)

Update most test/lint dependencies ([#15582](https://github.com/python/typeshed/pull/15582))

Update mypy to 1.20.0 ([#15588](https://github.com/python/typeshed/pull/15588))

## 4.4.10.20260223 (2026-02-23)

[reportlab] Add more annotations for pdfgen ([#15452](https://github.com/python/typeshed/pull/15452))

[reportlab] Use TypeIs for utils ([#15451](https://github.com/python/typeshed/pull/15451))

## 4.4.10.20260221 (2026-02-21)

[reportlab] Add more annotations for pdfbase ([#15431](https://github.com/python/typeshed/pull/15431))

## 4.4.10.20260216 (2026-02-16)

[reportlab] Update to 4.4.10 ([#15421](https://github.com/python/typeshed/pull/15421))

## 4.4.9.20260215 (2026-02-15)

[reportlab] Add more annotations for lib ([#15426](https://github.com/python/typeshed/pull/15426))

## 4.4.9.20260117 (2026-01-17)

[reportlab] Update to 4.4.9 ([#15290](https://github.com/python/typeshed/pull/15290))

## 4.4.7.20251223 (2025-12-23)

[stubsabot] Bump reportlab to 4.4.7 ([#15162](https://github.com/python/typeshed/pull/15162))

## 4.4.6.20251212 (2025-12-12)

[stubsabot] Bump reportlab to 4.4.6 ([#15125](https://github.com/python/typeshed/pull/15125))

Co-authored-by: stubsabot <>

## 4.4.5.20251121 (2025-11-21)

[reportlab] Update to 4.4.5 ([#15056](https://github.com/python/typeshed/pull/15056))

## 4.4.4.20250926 (2025-09-26)

fixed: reportlab - incorrect type on function parameter ([#14777](https://github.com/python/typeshed/pull/14777))

## 4.4.4.20250923 (2025-09-23)

[reportlab] Update to 4.4.4 ([#14762](https://github.com/python/typeshed/pull/14762))

## 4.4.1.20250914 (2025-09-14)

Update mypy to 1.18.1 ([#14699](https://github.com/python/typeshed/pull/14699))

## 4.4.1.20250822 (2025-08-22)

Add missing defaults to third-party stubs ([#14617](https://github.com/python/typeshed/pull/14617))

## 4.4.1.20250809 (2025-08-09)

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 4.4.1.20250602 (2025-06-02)

Update mypy to 1.16.0 ([#14194](https://github.com/python/typeshed/pull/14194))

Co-authored-by: Sebastian Rittau <srittau@rittau.biz>
Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 4.4.1.20250601 (2025-06-01)

[reportlab] Add # type: ignores ([#14202](https://github.com/python/typeshed/pull/14202))

Helps with #14194

## 4.4.1.20250527 (2025-05-27)

reportlab: add some types for canvas ([#14152](https://github.com/python/typeshed/pull/14152))

## 4.4.1.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

Update reportlab to 4.4.1 ([#14073](https://github.com/python/typeshed/pull/14073))

## 4.4.0.20250515 (2025-05-15)

reportlab: canvas.getPageNumber() returns int ([#14066](https://github.com/python/typeshed/pull/14066))

## 4.4.0.20250429 (2025-04-29)

Bump reportlab to 4.4.* ([#13857](https://github.com/python/typeshed/pull/13857))

## 4.3.1.20250401 (2025-04-01)

Add `__all__` part 2 ([#13719](https://github.com/python/typeshed/pull/13719))

---------

Co-authored-by: Avasam <samuel.06@hotmail.com>

## 4.3.1.20250219 (2025-02-19)

Bump reportlab to 4.3.1 ([#13510](https://github.com/python/typeshed/pull/13510))

## 4.2.5.20250130 (2025-01-30)

Upgrade Black and Ruff ([#13443](https://github.com/python/typeshed/pull/13443))

## 4.2.5.20241221 (2024-12-21)

Update to mypy 1.14 ([#13272](https://github.com/python/typeshed/pull/13272))

## 4.2.5.20241002 (2024-10-02)

[stubsabot] Bump reportlab to 4.2.5 ([#12719](https://github.com/python/typeshed/pull/12719))

Release: https://pypi.org/pypi/reportlab/4.2.5
Homepage: https://www.reportlab.com/
Repository: https://github.com/MrBitBucket/reportlab-mirror
Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/reportlab

If stubtest fails for this PR:
- Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
- Fix stubtest failures in another PR, then close this PR

Note that you will need to close and re-open the PR in order to trigger CI

Co-authored-by: stubsabot <>

## 4.2.4.20240930 (2024-09-30)

Bump reportlab to 4.2.4 ([#12701](https://github.com/python/typeshed/pull/12701))

## 4.2.2.20240819 (2024-08-19)

Forbid extremely long line lengths in non-autogenerated stubs ([#12537](https://github.com/python/typeshed/pull/12537))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 4.2.2.20240806 (2024-08-06)

Bump mypy to 1.11.1 ([#12463](https://github.com/python/typeshed/pull/12463))

## 4.2.2.20240701 (2024-07-01)

Bump reportlab to 4.2.2 ([#12227](https://github.com/python/typeshed/pull/12227))

## 4.2.0.20240627 (2024-06-27)

Add upstream_repository for reportlab ([#12223](https://github.com/python/typeshed/pull/12223))

This was found at https://docs.reportlab.com/releases/#reportlab-build-process

Pin reportlab to version 4.2.0 ([#12220](https://github.com/python/typeshed/pull/12220))

Part of #12213

## 4.2.0.20240530 (2024-05-30)

reportlab: Add some basic type hints for graphics rendering API ([#12051](https://github.com/python/typeshed/pull/12051))

## 4.2.0.20240525 (2024-05-25)

Adds stubs for reportlab ([#12013](https://github.com/python/typeshed/pull/12013))

