## [1.5.2.20261224](https://pypi.org/project/types-rasterio/1.5.2.20261224/) (2026-12-24)

* Enforce order of `float | int` ([#17379](https://github.com/python/typeshed/pull/17379))

## [1.5.2.20261217](https://pypi.org/project/types-rasterio/1.5.2.20261217/) (2026-12-17)

* Convert `FloatInt` to `float | int` ([#17179](https://github.com/python/typeshed/pull/17179))

## [1.5.2.20261204](https://pypi.org/project/types-rasterio/1.5.2.20261204/) (2026-12-04)

* Replace all `FloatInt` arguments that have an `int` default ([#16964](https://github.com/python/typeshed/pull/16964))

## [1.5.2.20261122](https://pypi.org/project/types-rasterio/1.5.2.20261122/) (2026-11-22)

* Replace final `FloatInt` instances ([#16887](https://github.com/python/typeshed/pull/16887))

    - `unittest.mock.ThreadingMixin.DEFAULT_TIMEOUT` was marked as final
    by accident.
    - `jenkins.DEFAULT_TIMEOUT` is a sentinel, not `float`.
    - Reportlab landscape and portrait only accept float arguments if they return only float values.

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [1.5.2.20261029](https://pypi.org/project/types-rasterio/1.5.2.20261029/) (2026-10-29)

* Fix rowcol operation return type ([#16352](https://github.com/python/typeshed/pull/16352))

## [1.5.2.20261028](https://pypi.org/project/types-rasterio/1.5.2.20261028/) (2026-10-28)

* Accept `Band` and `(dataset, bidx)` sources in `features.shapes` ([#16619](https://github.com/python/typeshed/pull/16619))

## [1.5.2.20261005](https://pypi.org/project/types-rasterio/1.5.2.20261005/) (2026-10-05)

* Bump rasterio to 1.5.2 ([#16458](https://github.com/python/typeshed/pull/16458))

    Release: https://pypi.org/pypi/rasterio/1.5.2 \
    Repository: https://github.com/rasterio/rasterio \
    Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/rasterio \
    Diff: https://github.com/rasterio/rasterio/compare/1.5.1...1.5.2

    Stubsabot analysis of the diff between the two releases:
     - 0 public Python files have been added.
     - 0 files included in typeshed's stubs have been deleted.
     - 10 files included in typeshed's stubs have been modified or renamed.
     - Total lines of Python code added: 251.
     - Total lines of Python code deleted: 94.

    If stubtest fails for this PR:
    - Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
    - Fix stubtest failures in another PR, then close this PR

    Co-authored-by: stubsabot <>

## [1.5.1.20260907](https://pypi.org/project/types-rasterio/1.5.1.20260907/) (2026-09-07)

* Accept int EPSG codes and any to_wkt provider in CRSInput ([#16294](https://github.com/python/typeshed/pull/16294))

    `CRS.from_user_input` dispatches on a `to_wkt` method before checking any
    concrete type, and reads a bare `int` as an EPSG code. Model the former as a
    `_SupportsToWkt` Protocol rather than taking a dependency on pyproj.

## [1.5.1.20260906](https://pypi.org/project/types-rasterio/1.5.1.20260906/) (2026-09-06)

* Allow WarpedVRT to take DatasetWriter ([#16156](https://github.com/python/typeshed/pull/16156))

## [1.5.1.20260819](https://pypi.org/project/types-rasterio/1.5.1.20260819/) (2026-08-19)

* 1.5.1 support ([#16180](https://github.com/python/typeshed/pull/16180))

## [1.5.0.20260810](https://pypi.org/project/types-rasterio/1.5.0.20260810/) (2026-08-10)

* Pin to 1.5.0 ([#16172](https://github.com/python/typeshed/pull/16172))

    Remove redundant stubtest-dependencies field

## [1.5.0.20260728](https://pypi.org/project/types-rasterio/1.5.0.20260728/) (2026-07-28)

* Accept WarpedVRT and __geo_interface__ geometries ([#16092](https://github.com/python/typeshed/pull/16092))

    Widen dataset parameters from the concrete DatasetReader to the shared \
    DatasetReaderBase so any readable dataset (including WarpedVRT) is \
    accepted, matching the runtime duck-typed contract:
    - merge.merge and stack.stack sources
    - features.geometry_window and features.dataset_features
    - mask.mask and mask.raster_geometry_mask
    - sample.sample_gen
    - the AnyDataset alias (now DatasetReaderBase | MemoryFile)

    Introduce a shared Geometry alias in _typing (a GeoJSON-like Mapping or \
    any object implementing __geo_interface__, e.g. shapely geometries) and \
    use it wherever the runtime unwraps __geo_interface__:
    - features.rasterize, geometry_mask, bounds, is_valid_geom, geometry_window
    - mask.mask and mask.raster_geometry_mask shapes
    - warp.transform_geom and _warp._transform_geom

    `Geometry` now lives in the blanket-allowlisted `rasterio._typing` module \
    and is only re-exported from `rasterio.features`.

## [1.5.0.20260724](https://pypi.org/project/types-rasterio/1.5.0.20260724/) (2026-07-24)

* Import `Self` from `typing_extensions` ([#16080](https://github.com/python/typeshed/pull/16080))

* Add stubs ([#15884](https://github.com/python/typeshed/pull/15884))

