## [26.2.0.20261230](https://pypi.org/project/types-boltons/26.2.0.20261230/) (2026-12-30)

* Preserve text and byte types through spooled file operations ([#17418](https://github.com/python/typeshed/pull/17418))

## [26.2.0.20261226](https://pypi.org/project/types-boltons/26.2.0.20261226/) (2026-12-26)

* Fix the return type of unwrap_text when ending is None ([#17389](https://github.com/python/typeshed/pull/17389))

## [26.2.0.20261223](https://pypi.org/project/types-boltons/26.2.0.20261223/) (2026-12-23)

* Accept attribute names in cachedmethod ([#17269](https://github.com/python/typeshed/pull/17269))

    Signed-off-by: Emmanuel Ferdman <emmanuelferdman@gmail.com>

* Preserve element types in split, strip and windowed results ([#17282](https://github.com/python/typeshed/pull/17282))

## [26.2.0.20261221](https://pypi.org/project/types-boltons/26.2.0.20261221/) (2026-12-21)

* Type first and one results ([#17035](https://github.com/python/typeshed/pull/17035))

## [26.2.0.20261218](https://pypi.org/project/types-boltons/26.2.0.20261218/) (2026-12-18)

* Preserve element types in unique and unique_iter ([#17219](https://github.com/python/typeshed/pull/17219))

## [26.2.0.20261217](https://pypi.org/project/types-boltons/26.2.0.20261217/) (2026-12-17)

* Type OrderedMultiDict.todict multi results ([#17053](https://github.com/python/typeshed/pull/17053))

    Co-authored-by: Lushiyao5 <321342421+Lushiyao5@users.noreply.github.com>

* Preserve classproperty getter types ([#17050](https://github.com/python/typeshed/pull/17050))

    Co-authored-by: Lushiyao5 <321342421+Lushiyao5@users.noreply.github.com>

## [26.2.0.20261216](https://pypi.org/project/types-boltons/26.2.0.20261216/) (2026-12-16)

* Bump boltons to 26.2.* ([#16362](https://github.com/python/typeshed/pull/16362))

    Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

* Accept supported step and stop types in boltons.daterange ([#16957](https://github.com/python/typeshed/pull/16957))

    Co-authored-by: Lushiyao5 <321342421+Lushiyao5@users.noreply.github.com>

* Infer boltons describe results from the requested format ([#16968](https://github.com/python/typeshed/pull/16968))

    Co-authored-by: Lushiyao5 <321342421+Lushiyao5@users.noreply.github.com>

* Accept histogram count pairs in boltons formatting stub ([#16958](https://github.com/python/typeshed/pull/16958))

* Accept mapping and pair inputs in MultiReplace ([#17034](https://github.com/python/typeshed/pull/17034))

* Type OrderedMultiDict sorting callbacks ([#17052](https://github.com/python/typeshed/pull/17052))

* Preserve OrderedMultiDict pop defaults ([#17051](https://github.com/python/typeshed/pull/17051))

* Preserve pairwise element and end types ([#17059](https://github.com/python/typeshed/pull/17059))

## [26.1.0.20261215](https://pypi.org/project/types-boltons/26.1.0.20261215/) (2026-12-15)

* Accept arbitrary inputs in issubclass ([#17047](https://github.com/python/typeshed/pull/17047))

* Correct boltons IndexedSet iter_slice bounds and item type ([#16971](https://github.com/python/typeshed/pull/16971))

* Preserve the selected option type in boltons ceil and floor ([#16970](https://github.com/python/typeshed/pull/16970))

* Distinguish indexing and slicing for boltons Bits ([#16969](https://github.com/python/typeshed/pull/16969))

* Correct fractional return types in boltons.timeutils ([#16956](https://github.com/python/typeshed/pull/16956))

* Accept bool values for boltons slugify ascii flag ([#16955](https://github.com/python/typeshed/pull/16955))

* Correct the return type of boltons.strutils.gzip_bytes ([#16954](https://github.com/python/typeshed/pull/16954))

## [26.1.0.20261204](https://pypi.org/project/types-boltons/26.1.0.20261204/) (2026-12-04)

* Replace all `FloatInt` arguments that have an `int` default ([#16964](https://github.com/python/typeshed/pull/16964))

## [26.1.0.20261122](https://pypi.org/project/types-boltons/26.1.0.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [26.1.0.20261115](https://pypi.org/project/types-boltons/26.1.0.20261115/) (2026-11-15)

* Narrow `MutableSet` in-place operators ([#16634](https://github.com/python/typeshed/pull/16634))

## [26.1.0.20261029](https://pypi.org/project/types-boltons/26.1.0.20261029/) (2026-10-29)

* Fix set xor return types for abstract sets ([#16127](https://github.com/python/typeshed/pull/16127))

## [26.1.0.20261021](https://pypi.org/project/types-boltons/26.1.0.20261021/) (2026-10-21)

* Fix to_dict() return types in tbutils ([#16493](https://github.com/python/typeshed/pull/16493))

## [26.1.0.20260907](https://pypi.org/project/types-boltons/26.1.0.20260907/) (2026-09-07)

* Add `functools.partial.__get__` for Python 3.14 ([#15977](https://github.com/python/typeshed/pull/15977))

    partial became a descriptor in 3.14 (python/cpython#121027).

    Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

## [26.1.0.20260724](https://pypi.org/project/types-boltons/26.1.0.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## [26.1.0.20260722](https://pypi.org/project/types-boltons/26.1.0.20260722/) (2026-07-22)

* Update to 26.1.* ([#16058](https://github.com/python/typeshed/pull/16058))

## 25.0.0.20260612 (2026-06-12)

[boltons] Improve dictutils stubs ([#15879](https://github.com/python/typeshed/pull/15879))

## 25.0.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 25.0.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 25.0.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 25.0.0.20260402 (2026-04-02)

Update most test/lint dependencies ([#15582](https://github.com/python/typeshed/pull/15582))

## 25.0.0.20250919 (2025-09-19)

Fix type of data return by `boltons.strutils.int_ranges_from_int_list` ([#14740](https://github.com/python/typeshed/pull/14740))

## 25.0.0.20250822 (2025-08-22)

Add __slots__ to third-party packages using stubdefaulter ([#14619](https://github.com/python/typeshed/pull/14619))

Add missing defaults to third-party stubs ([#14617](https://github.com/python/typeshed/pull/14617))

## 25.0.0.20250809 (2025-08-09)

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 25.0.0.20250703 (2025-07-03)

Make Mapping.get(default) more constrained ([#14360](https://github.com/python/typeshed/pull/14360))

## 25.0.0.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

## 25.0.0.20250326 (2025-03-26)

Add `__all__` ([#13704](https://github.com/python/typeshed/pull/13704))

## 25.0.0.20250304 (2025-03-04)

Drop flake8-noqa and remove workarounds to work with Ruff ([#13571](https://github.com/python/typeshed/pull/13571))

Enable Ruff PLC (Pylint Convention) ([#13306](https://github.com/python/typeshed/pull/13306))

## 25.0.0.20250223 (2025-02-23)

Updates to boltons types ([#13517](https://github.com/python/typeshed/pull/13517))

## 25.0.0.20250210 (2025-02-10)

Bump boltons to 25.0.* ([#13481](https://github.com/python/typeshed/pull/13481))

Co-authored-by: pre-commit-ci[bot] <66853113+pre-commit-ci[bot]@users.noreply.github.com>

## 24.1.0.20241221 (2024-12-21)

Update to mypy 1.14 ([#13272](https://github.com/python/typeshed/pull/13272))

## 24.1.0.20241113 (2024-11-13)

Bump boltons to 24.1.* ([#12970](https://github.com/python/typeshed/pull/12970))

Co-authored-by: Alex Waygood <alex.waygood@gmail.com>

## 24.0.0.20240423 (2024-04-23)

Bump boltons to 24.0.* ([#11804](https://github.com/python/typeshed/pull/11804))

## 23.1.0.20240331 (2024-03-31)

Remove bare Incomplete annotations in third-party stubs ([#11671](https://github.com/python/typeshed/pull/11671))

## 23.1.0.20240310 (2024-03-10)

Bump mypy to 1.9, add to json.encoder, small fixups ([#11549](https://github.com/python/typeshed/pull/11549))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 23.1.0.20240106 (2024-01-06)

Update typing_extensions imports in third-party stubs ([#11245](https://github.com/python/typeshed/pull/11245))

## 23.1.0.0 (2023-11-30)

Bump boltons to 23.1.* ([#11083](https://github.com/python/typeshed/pull/11083))

## 23.0.0.2 (2023-11-22)

third-party stubs: Add several missing `__del__` methods ([#11054](https://github.com/python/typeshed/pull/11054))

## 23.0.0.1 (2023-07-20)

Add an upstream_repository field to METADATA.toml ([#10487](https://github.com/python/typeshed/pull/10487))

Closes: #10478

## 23.0.0.0 (2023-06-07)

add boltons ([#8892](https://github.com/python/typeshed/pull/8892))

Co-authored-by: Andrey Maslennikov <andrew.maslennikov@gmail.com>
Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>
Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

