## [3.7.0.20270101](https://pypi.org/project/types-networkx/3.7.0.20270101/) (2027-01-01)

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

## [3.7.0.20261230](https://pypi.org/project/types-networkx/3.7.0.20261230/) (2026-12-30)

* Accept dict-of-lists adjacency in Graph constructors ([#17405](https://github.com/python/typeshed/pull/17405))

* Accept a list of node shapes in draw_networkx_nodes ([#17493](https://github.com/python/typeshed/pull/17493))

## [3.7.0.20261229](https://pypi.org/project/types-networkx/3.7.0.20261229/) (2026-12-29)

* Allow `weight=None` when converting a graph to an array ([#17544](https://github.com/python/typeshed/pull/17544))

## [3.7.0.20261227](https://pypi.org/project/types-networkx/3.7.0.20261227/) (2026-12-27)

* Use `float | int` instead of `int | float` ([#17499](https://github.com/python/typeshed/pull/17499))

    Enforce flake8-pyi `Y070`

## [3.7.0.20261221](https://pypi.org/project/types-networkx/3.7.0.20261221/) (2026-12-21)

* Update stubs for mypy 2.5.0 ([#17256](https://github.com/python/typeshed/pull/17256))

## [3.7.0.20261220](https://pypi.org/project/types-networkx/3.7.0.20261220/) (2026-12-20)

* Accept custom attributes in unweighted shortest paths ([#16897](https://github.com/python/typeshed/pull/16897))

## [3.7.0.20261218](https://pypi.org/project/types-networkx/3.7.0.20261218/) (2026-12-18)

* Accept undirected graphs in chordless_cycles ([#17215](https://github.com/python/typeshed/pull/17215))

## [3.7.0.20261217](https://pypi.org/project/types-networkx/3.7.0.20261217/) (2026-12-17)

* Bump networkx to 3.7 ([#16424](https://github.com/python/typeshed/pull/16424))

    Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

* Overload single_source/multi_source dijkstra and bellman_ford on target ([#16746](https://github.com/python/typeshed/pull/16746))

    These three functions return (distance, path) when target is given and
    (distances, paths) otherwise, but the stubs returned the union of both so
    callers had to narrow manually. Split each into @overload on target,
    mirroring the existing shortest_path overloads in generic.pyi, and drop the
    stale # TODO: overload on target comments.

    Fixes #16744

## [3.6.1.20261216](https://pypi.org/project/types-networkx/3.6.1.20261216/) (2026-12-16)

* Preserve node types and allow fractional harmonic centrality scores ([#17143](https://github.com/python/typeshed/pull/17143))

* Accept a single node in reciprocity and type its results ([#17165](https://github.com/python/typeshed/pull/17165))

* Fix the return types of bridges and local_bridges ([#17181](https://github.com/python/typeshed/pull/17181))

* Fix the item type of biconnected_components ([#17180](https://github.com/python/typeshed/pull/17180))

## [3.6.1.20261204](https://pypi.org/project/types-networkx/3.6.1.20261204/) (2026-12-04)

* Replace all `FloatInt` arguments that have an `int` default ([#16964](https://github.com/python/typeshed/pull/16964))

## [3.6.1.20261126](https://pypi.org/project/types-networkx/3.6.1.20261126/) (2026-11-26)

* Preserve the node type in isolates() ([#16902](https://github.com/python/typeshed/pull/16902))

## [3.6.1.20261122](https://pypi.org/project/types-networkx/3.6.1.20261122/) (2026-11-22)

* Replace final `FloatInt` instances ([#16887](https://github.com/python/typeshed/pull/16887))

    - `unittest.mock.ThreadingMixin.DEFAULT_TIMEOUT` was marked as final
    by accident.
    - `jenkins.DEFAULT_TIMEOUT` is a sentinel, not `float`.
    - Reportlab landscape and portrait only accept float arguments if they return only float values.

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [3.6.1.20261119](https://pypi.org/project/types-networkx/3.6.1.20261119/) (2026-11-19)

* Allow scalar values with attribute name in set_edge_attributes and set_node_attributes ([#16693](https://github.com/python/typeshed/pull/16693))

* Fix NodeDataView return type for string attribute in nodes(data=...) ([#16695](https://github.com/python/typeshed/pull/16695))

## [3.6.1.20261117](https://pypi.org/project/types-networkx/3.6.1.20261117/) (2026-11-17)

* Fix all-pairs shortest_path target key type ([#16851](https://github.com/python/typeshed/pull/16851))

* Use concrete node types for the sudoku, internet AS, joint degree and spectral forge generators ([#16842](https://github.com/python/typeshed/pull/16842))

## [3.6.1.20261114](https://pypi.org/project/types-networkx/3.6.1.20261114/) (2026-11-14)

* Use concrete node types for the atlas, cograph and duplication generators ([#16793](https://github.com/python/typeshed/pull/16793))

## [3.6.1.20261108](https://pypi.org/project/types-networkx/3.6.1.20261108/) (2026-11-08)

* Replace Incomplete in graph-returning algorithm stubs ([#16729](https://github.com/python/typeshed/pull/16729))

## [3.6.1.20261107](https://pypi.org/project/types-networkx/3.6.1.20261107/) (2026-11-07)

* Fix typos in stub comments ([#16715](https://github.com/python/typeshed/pull/16715))

    Co-authored-by: Claude Opus 5 <noreply@anthropic.com>

## [3.6.1.20261031](https://pypi.org/project/types-networkx/3.6.1.20261031/) (2026-10-31)

* Use concrete node types for the caveman, ring of cliques, windmill and LFR generators ([#16661](https://github.com/python/typeshed/pull/16661))

* Use concrete node types for the small named graph generators ([#16662](https://github.com/python/typeshed/pull/16662))

## [3.6.1.20261029](https://pypi.org/project/types-networkx/3.6.1.20261029/) (2026-10-29)

* Use concrete types for the random tree generators ([#16617](https://github.com/python/typeshed/pull/16617))

* Use concrete node types for the Harary, circulant and expander generators ([#16635](https://github.com/python/typeshed/pull/16635))

## [3.6.1.20261024](https://pypi.org/project/types-networkx/3.6.1.20261024/) (2026-10-24)

* Use concrete node types for a few generators ([#16603](https://github.com/python/typeshed/pull/16603))

* Return the input node type from center, centroid and moral_graph ([#16602](https://github.com/python/typeshed/pull/16602))

## [3.6.1.20261021](https://pypi.org/project/types-networkx/3.6.1.20261021/) (2026-10-21)

* Return the input graph type from transitive_closure ([#16556](https://github.com/python/typeshed/pull/16556))

    Co-authored-by: Daniel Shafer <dan@danielshafer.com>

* Return the input graph type from compose_all ([#16555](https://github.com/python/typeshed/pull/16555))

    Co-authored-by: Daniel Shafer <dan@danielshafer.com>

* Accept any node type in graph functions that took Graph[Hashable] ([#16557](https://github.com/python/typeshed/pull/16557))

    Graph is invariant in its node type, so Graph[Hashable] rejected
    Graph[str] and similar graphs. Use the _Node type variable, like the
    other functions in the module.

* Type max_flow_min_cost endpoints as nodes ([#16559](https://github.com/python/typeshed/pull/16559))

## [3.6.1.20261018](https://pypi.org/project/types-networkx/3.6.1.20261018/) (2026-10-18)

* Accept a Callable as relabel_nodes mapping ([#16552](https://github.com/python/typeshed/pull/16552))

## [3.6.1.20261006](https://pypi.org/project/types-networkx/3.6.1.20261006/) (2026-10-06)

* Enable Ruff rule RUF036 ([#16477](https://github.com/python/typeshed/pull/16477))

    Co-authored-by: pre-commit-ci[bot] <66853113+pre-commit-ci[bot]@users.noreply.github.com>

## [3.6.1.20260911](https://pypi.org/project/types-networkx/3.6.1.20260911/) (2026-09-11)

* Accept any node and edge data types in the drawing functions ([#16371](https://github.com/python/typeshed/pull/16371))

## [3.6.1.20260903](https://pypi.org/project/types-networkx/3.6.1.20260903/) (2026-09-03)

* Make numpy dependency optional ([#16297](https://github.com/python/typeshed/pull/16297))

## [3.6.1.20260728](https://pypi.org/project/types-networkx/3.6.1.20260728/) (2026-07-28)

* Improve type coverage ([#16028](https://github.com/python/typeshed/pull/16028))

## [3.6.1.20260724](https://pypi.org/project/types-networkx/3.6.1.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 3.6.1.20260624 (2026-06-24)

[networkx] Fix regression tests ([#15932](https://github.com/python/typeshed/pull/15932))

The latest numpy release uses `type` statements, which were introduced
in Python 3.12. Therefore, we can't run the regression tests with
Python 3.10 and 3.11.

## 3.6.1.20260612 (2026-06-12)

[networkx] Fix type hints for networkx birank personalization parameters ([#15889](https://github.com/python/typeshed/pull/15889))

## 3.6.1.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 3.6.1.20260513 (2026-05-13)

[networkx] Fully type communicability(_alg) ([#15781](https://github.com/python/typeshed/pull/15781))

## 3.6.1.20260512 (2026-05-12)

[networkx] Add generic type for node and edge data ([#15660](https://github.com/python/typeshed/pull/15660))

## 3.6.1.20260508 (2026-05-08)

Drop 3.9 support for third-party packages ([#15707](https://github.com/python/typeshed/pull/15707))

Inline some unnecessary type aliases

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 3.6.1.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 3.6.1.20260402 (2026-04-02)

Rename `requires` to `dependencies` in METADATA files ([#15594](https://github.com/python/typeshed/pull/15594))

Update most test/lint dependencies ([#15582](https://github.com/python/typeshed/pull/15582))

## 3.6.1.20260321 (2026-03-21)

[networkx] Enhance annotation for Networkx.Graph.add_weighted_edges_from ([#15528](https://github.com/python/typeshed/pull/15528))

## 3.6.1.20260303 (2026-03-03)

[networkx] Graph/MultiGraph inherited methods return Self ([#15453](https://github.com/python/typeshed/pull/15453))

## 3.6.1.20260210 (2026-02-10)

Officially remove Python 3.9 support ([#15360](https://github.com/python/typeshed/pull/15360))

## 3.6.1.20251220 (2025-12-20)

[networkx] Update usages of `SupportsGetItem` that should be more restrictive ([#14795](https://github.com/python/typeshed/pull/14795))

## 3.6.1.20251212 (2025-12-12)

[networkx] add stubs for `networkx.utils.union_find.UnionFind` ([#15126](https://github.com/python/typeshed/pull/15126))

## 3.6.1.20251210 (2025-12-10)

[networkx] Update to 3.6.1 ([#15123](https://github.com/python/typeshed/pull/15123))

## 3.6.0.20251127 (2025-11-27)

[networkx] Update to 3.6 ([#15086](https://github.com/python/typeshed/pull/15086))

## 3.5.0.20251106 (2025-11-06)

Add annotations to `networkx.algorithms.approximation.treewidth` ([#14983](https://github.com/python/typeshed/pull/14983))

networkx: fix link argument deprecation warning ([#14982](https://github.com/python/typeshed/pull/14982))

## 3.5.0.20251104 (2025-11-04)

Merge networkx Graph classes from python-type-stubs and address a few recent issues ([#14597](https://github.com/python/typeshed/pull/14597))

## 3.5.0.20251001 (2025-10-01)

networkx: Add type annotation to all `G` params ([#14796](https://github.com/python/typeshed/pull/14796))

## 3.5.0.20250918 (2025-09-18)

Fix regression in DiDegreeView ([#14732](https://github.com/python/typeshed/pull/14732))

## 3.5.0.20250914 (2025-09-14)

Update mypy to 1.18.1 ([#14699](https://github.com/python/typeshed/pull/14699))

## 3.5.0.20250901 (2025-09-01)

networkx: Fix incompletes in connectivity/connectivity ([#14661](https://github.com/python/typeshed/pull/14661))

networkx: Update approximation/connectivity.pyi ([#14662](https://github.com/python/typeshed/pull/14662))

## 3.5.0.20250830 (2025-08-30)

networkx: Add return types to algorithms/approximation/clique.pyi ([#14660](https://github.com/python/typeshed/pull/14660))

## 3.5.0.20250829 (2025-08-29)

networkx: Add all_simple_path target typing in simple_paths.pyi ([#14656](https://github.com/python/typeshed/pull/14656))

Adds typing for the target argument of all_simple_paths and all_simple_edge_paths, which per the documentation take either a single node or an iterable of nodes.

## 3.5.0.20250827 (2025-08-27)

networkx: complete the link_analysis algorithms module ([#14627](https://github.com/python/typeshed/pull/14627))

networkx: (almost) complete the traversal algorithms module ([#14628](https://github.com/python/typeshed/pull/14628))

## 3.5.0.20250823 (2025-08-23)

fix up some C signatures ([#14624](https://github.com/python/typeshed/pull/14624))

a few issues exposed after https://github.com/python/mypy/pull/18259 was merged

networkx: fix and complete functions related to the dot interface ([#14600](https://github.com/python/typeshed/pull/14600))

## 3.5.0.20250822 (2025-08-22)

Add __slots__ to third-party packages using stubdefaulter ([#14619](https://github.com/python/typeshed/pull/14619))

## 3.5.0.20250821 (2025-08-21)

networkx Final and Literal from python-type-stubs ([#14601](https://github.com/python/typeshed/pull/14601))

Correct type annotations on NetworkX DiGraphs ([#14595](https://github.com/python/typeshed/pull/14595))

Add detailed stubs for networkx.drawing.nx_pydot ([#14594](https://github.com/python/typeshed/pull/14594))

networkx: complete the nx_latex module ([#14581](https://github.com/python/typeshed/pull/14581))

## 3.5.0.20250819 (2025-08-19)

networkx: complete the layout module ([#14580](https://github.com/python/typeshed/pull/14580))

networkx: (almost) complete the nx_pylab module ([#14579](https://github.com/python/typeshed/pull/14579))

## 3.5.0.20250816 (2025-08-16)

complete  networkx/digraph.pyi addresses #14499 follows #14509 ([#14569](https://github.com/python/typeshed/pull/14569))

## 3.5.0.20250812 (2025-08-12)

networkx: annotate the linalg module ([#14551](https://github.com/python/typeshed/pull/14551))

networkx: improve the multigraph module ([#14506](https://github.com/python/typeshed/pull/14506))

networkx: complete the astar and generic modules in shortest_paths ([#14550](https://github.com/python/typeshed/pull/14550))

networkx: improve the nx_agraph module ([#14554](https://github.com/python/typeshed/pull/14554))

## 3.5.0.20250809 (2025-08-09)

networkx: complete the components module ([#14507](https://github.com/python/typeshed/pull/14507))

networkx: improve the shortest_paths.weighted module ([#14508](https://github.com/python/typeshed/pull/14508))

Complete networkx/graph.pyi. #14499 ([#14509](https://github.com/python/typeshed/pull/14509))

## 3.5.0.20250728 (2025-07-28)

Remove pytype workarounds from third-party stubs ([#14471](https://github.com/python/typeshed/pull/14471))

## 3.5.0.20250727 (2025-07-27)

networkx: improve the cycles module ([#14459](https://github.com/python/typeshed/pull/14459))

networkx: improve the distance_measures module ([#14461](https://github.com/python/typeshed/pull/14461))

## 3.5.0.20250712 (2025-07-12)

Correct type hints for networkx/algorithms/flow/mincost.pyi ([#14395](https://github.com/python/typeshed/pull/14395))

## 3.5.0.20250709 (2025-07-09)

networkx: All return types from python-type-stubs ([#14256](https://github.com/python/typeshed/pull/14256))

## 3.5.0.20250701 (2025-07-01)

[networkx] completed type annotation for `equivalence_classes` ([#14352](https://github.com/python/typeshed/pull/14352))

## 3.5.0.20250610 (2025-06-10)

[networkx] Correct argument type for from_nested_tuple ([#14218](https://github.com/python/typeshed/pull/14218))

## 3.5.0.20250531 (2025-05-31)

Bump networkx to 3.5 ([#14196](https://github.com/python/typeshed/pull/14196))

## 3.4.2.20250527 (2025-05-27)

Bump `importlib` to 3.14 ([#14138](https://github.com/python/typeshed/pull/14138))

## 3.4.2.20250523 (2025-05-23)

networkx: Add symbols from python-type-stubs ([#14084](https://github.com/python/typeshed/pull/14084))

## 3.4.2.20250515 (2025-05-15)

Update nx_pylab.pyi: allow node_color to be a list of strings as well ([#14057](https://github.com/python/typeshed/pull/14057))

networkx: type `is_*` and  `has_*` functions ([#14054](https://github.com/python/typeshed/pull/14054))

## 3.4.2.20250514 (2025-05-14)

networkx: consistent `Unknown | None = None` ([#14027](https://github.com/python/typeshed/pull/14027))

## 3.4.2.20250513 (2025-05-13)

networkx: `ignore_missing_stub = false` ([#13968](https://github.com/python/typeshed/pull/13968))

## 3.4.2.20250509 (2025-05-09)

networkx: add all missing `__all__` ([#13956](https://github.com/python/typeshed/pull/13956))

## 3.4.2.20250507 (2025-05-07)

networkx: Most nodelist params are collections ([#13945](https://github.com/python/typeshed/pull/13945))

## 3.4.2.20250426 (2025-04-26)

Fix generics in NetworkX ([#13864](https://github.com/python/typeshed/pull/13864))

## 3.4.2.20250319 (2025-03-19)

[networkx] Fix a few annotations in AtlasView and Graph ([#13656](https://github.com/python/typeshed/pull/13656))

## 3.4.2.20250312 (2025-03-12)

[networkx] Fix argument type of node_connected_component ([#13612](https://github.com/python/typeshed/pull/13612))

## 3.4.2.20250304 (2025-03-04)

Add edges() override in MultiGraph to support the "keys" argument ([#13567](https://github.com/python/typeshed/pull/13567))

Enable Ruff PLC (Pylint Convention) ([#13306](https://github.com/python/typeshed/pull/13306))

## 3.4.2.20250227 (2025-02-27)

[networkx] Add annotations for `MultiDiGraph` ([#13319](https://github.com/python/typeshed/pull/13319))

Extract NetworkX types from docstrings ([#13458](https://github.com/python/typeshed/pull/13458))

## 3.4.2.20241227 (2024-12-27)

Enable Ruff PGH rules ([#13304](https://github.com/python/typeshed/pull/13304))

## 3.4.2.20241115 (2024-11-15)

Update networkx stubs for 3.4.2 ([#13001](https://github.com/python/typeshed/pull/13001))

## 3.3.0.20241112 (2024-11-12)

Remove numpy pins from several stubs ([#12993](https://github.com/python/typeshed/pull/12993))

## 3.3.0.20241020 (2024-10-20)

Update mypy to 1.12.0 ([#12859](https://github.com/python/typeshed/pull/12859))

## 3.3.0.20241009 (2024-10-09)

Bump networkx to 3.3 ([#11727](https://github.com/python/typeshed/pull/11727))

## 3.2.1.20240918 (2024-09-18)

 fix: weight parameter type for networkx.algorithms.shortest_paths ([#12663](https://github.com/python/typeshed/pull/12663))

## 3.2.1.20240907 (2024-09-07)

Fix networkx `DiDegreeView.__call__()` can return `int` ([#12472](https://github.com/python/typeshed/pull/12472))

Fix networkx `DiDegreeView.__call__()`

`DiDegreeView.__call__()` can return an integer if a single node is specified, as is also documented in the docstrings of the method:

https://github.com/networkx/networkx/blob/89718e0514bded93ded5b00aed755a4474c1dc6f/networkx/classes/digraph.py#L1198-L1199

Implementation:

https://github.com/networkx/networkx/blob/89718e0514bded93ded5b00aed755a4474c1dc6f/networkx/classes/reportviews.py#L436-L437

## 3.2.1.20240820 (2024-08-20)

Pin numpy in various stubs ([#12554](https://github.com/python/typeshed/pull/12554))

## 3.2.1.20240813 (2024-08-13)

Add graph attribute to networkx.Graph ([#12505](https://github.com/python/typeshed/pull/12505))

## 3.2.1.20240811 (2024-08-11)

networkx: Fix stubtest errors and remove numpy version pin ([#12477](https://github.com/python/typeshed/pull/12477))

## 3.2.1.20240806 (2024-08-06)

Bump mypy to 1.11.1 ([#12463](https://github.com/python/typeshed/pull/12463))

## 3.2.1.20240703 (2024-07-03)

add stubs for networx.has_path ([#12252](https://github.com/python/typeshed/pull/12252))

## 3.2.1.20240618 (2024-06-18)

Pin various stubs to numpy to < 2 ([#12152](https://github.com/python/typeshed/pull/12152))

Fixes #12146

## 3.2.1.20240531 (2024-05-31)

[networks] Fix some functions requiring DiGraph objects ([#12066](https://github.com/python/typeshed/pull/12066))

## 3.2.1.20240518 (2024-05-18)

add networkx.topological_generations ([#11927](https://github.com/python/typeshed/pull/11927))

## 3.2.1.20240425 (2024-04-25)

[networkx] Fix incremental_closeness_centrality argument type ([#11828](https://github.com/python/typeshed/pull/11828))

## 3.2.1.20240424 (2024-04-24)

Annotate a few NetworkX algorithm types ([#11811](https://github.com/python/typeshed/pull/11811))

## 3.2.1.20240331 (2024-03-31)

Remove bare Incomplete annotations in third-party stubs ([#11671](https://github.com/python/typeshed/pull/11671))

## 3.2.1.20240313 (2024-03-13)

networkx: add another overload to OutEdgeView.__call__(). ([#11578](https://github.com/python/typeshed/pull/11578))

It's common to call the 'edges' property of a DiGraph with an 'nbunch'
argument and no other arguments (see the Examples section of
https://networkx.org/documentation/stable/reference/classes/generated/networkx.DiGraph.out_edges.html).
None of the existing overloads allow this.

## 3.2.1.20240210 (2024-02-10)

Fix networkx stub; location of subgraph_view, etc. ([#11385](https://github.com/python/typeshed/pull/11385))

## 3.2.1.20240205 (2024-02-05)

A new shade of Black ([#11362](https://github.com/python/typeshed/pull/11362))

## 3.2.1.20240201 (2024-02-01)

Bump networkx to 3.2.1 ([#11336](https://github.com/python/typeshed/pull/11336))

## 3.1.0.20240116 (2024-01-16)

Add more networkx annotations for networkx.algorithms.dag ([#11224](https://github.com/python/typeshed/pull/11224))

## 3.1.0.20240106 (2024-01-06)

Update typing_extensions imports in third-party stubs ([#11245](https://github.com/python/typeshed/pull/11245))

## 3.1.0.20231220 (2023-12-20)

Add some missing networkx annotations ([#11181](https://github.com/python/typeshed/pull/11181))

Fix annotation for networkx.subgraph_view ([#11180](https://github.com/python/typeshed/pull/11180))

## 3.1.0.0 (2023-12-16)

Add networkx stubs ([#10544](https://github.com/python/typeshed/pull/10544))

Co-authored-by: Avasam <samuel.06@hotmail.com>
Co-authored-by: Audrey Dutcher <audrey@rhelmot.io>

