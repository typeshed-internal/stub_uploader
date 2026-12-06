## [0.13.0.20261206](https://pypi.org/project/types-pyogrio/0.13.0.20261206/) (2026-12-06)

* Replace FloatInt with proper types ([#17010](https://github.com/python/typeshed/pull/17010))

## [0.13.0.20261122](https://pypi.org/project/types-pyogrio/0.13.0.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [0.13.0.20261114](https://pypi.org/project/types-pyogrio/0.13.0.20261114/) (2026-11-14)

* Update ty to 0.0.98 ([#16790](https://github.com/python/typeshed/pull/16790))

    * Update ty to 0.0.98

    * Update rule name

## [0.13.0.20260807](https://pypi.org/project/types-pyogrio/0.13.0.20260807/) (2026-08-07)

* Run Pyrefly on typeshed stubs in CI ([#16155](https://github.com/python/typeshed/pull/16155))

## [0.13.0.20260728](https://pypi.org/project/types-pyogrio/0.13.0.20260728/) (2026-07-28)

* Use optional-dependencies for third-party packages ([#16089](https://github.com/python/typeshed/pull/16089))

## 0.13.0.20260716 (2026-07-16)

Run ty on typeshed stubs in CI ([#16013](https://github.com/python/typeshed/pull/16013))

Add a pinned ty check for the standard-library and third-party stubs across Python 3.10-3.14 and the supported target platforms. The runner honors stdlib/VERSIONS, resolves checked-in stub packages and their external dependencies, and avoids duplicate published stub packages that shadow local sources.

Match pyright's policy for non-actionable override and deprecation diagnostics, add narrowly scoped ignores beside existing checker exceptions, and exclude only the obsolete requests and legacy distutils stubs. Check geopandas, seaborn, and shapely on every target version, with two existing pandas-stubs type-bound exceptions mirrored for ty. Also fix the remaining Windows-only dateutil builtin-name collision discovered by the new check.

Closes #15999.

## 0.13.0.20260712 (2026-07-12)

Add pyogrio stubs ([#16004](https://github.com/python/typeshed/pull/16004))

