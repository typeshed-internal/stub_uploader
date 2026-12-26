## [3.3.0.20261226](https://pypi.org/project/types-WTForms/3.3.0.20261226/) (2026-12-26)

* Add `Choice` to `DataListChoice.from_input` ([#17458](https://github.com/python/typeshed/pull/17458))

* Make RangeInput inherit from NumberInput ([#17341](https://github.com/python/typeshed/pull/17341))

* Fix `enum_datalist` return type ([#17457](https://github.com/python/typeshed/pull/17457))

## [3.3.0.20261223](https://pypi.org/project/types-WTForms/3.3.0.20261223/) (2026-12-23)

* Replace FloatInt with float | int ([#17285](https://github.com/python/typeshed/pull/17285))

## [3.3.0.20261201](https://pypi.org/project/types-WTForms/3.3.0.20261201/) (2026-12-01)

* Fix None defaults, translations_cache key type, and DateTimeLocalField.tz ([#16938](https://github.com/python/typeshed/pull/16938))

## [3.3.0.20261122](https://pypi.org/project/types-WTForms/3.3.0.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [3.3.0.20261104](https://pypi.org/project/types-WTForms/3.3.0.20261104/) (2026-11-04)

* Accept lazy strings for labels, descriptions and messages ([#16507](https://github.com/python/typeshed/pull/16507))

## [3.3.0.20261103](https://pypi.org/project/types-WTForms/3.3.0.20261103/) (2026-11-03)

* Update stubs for 3.3.0 ([#16604](https://github.com/python/typeshed/pull/16604))

## 3.2.1.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 3.2.1.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 3.2.1.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 3.2.1.20260402 (2026-04-02)

Rename `requires` to `dependencies` in METADATA files ([#15594](https://github.com/python/typeshed/pull/15594))

Update mypy to 1.20.0 ([#15588](https://github.com/python/typeshed/pull/15588))

## 3.2.1.20260312 (2026-03-12)

[wtforms] Fix variance issues with SelectField.choices ([#15503](https://github.com/python/typeshed/pull/15503))

## 3.2.1.20250809 (2025-08-09)

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 3.2.1.20250602 (2025-06-02)

Update mypy to 1.16.0 ([#14194](https://github.com/python/typeshed/pull/14194))

Co-authored-by: Sebastian Rittau <srittau@rittau.biz>
Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 3.2.1.20250401 (2025-04-01)

Add `__all__` part 2 ([#13719](https://github.com/python/typeshed/pull/13719))

---------

Co-authored-by: Avasam <samuel.06@hotmail.com>

## 3.2.1.20250304 (2025-03-04)

Enable Ruff PLC (Pylint Convention) ([#13306](https://github.com/python/typeshed/pull/13306))

## 3.2.1.20241221 (2024-12-21)

Update to mypy 1.14 ([#13272](https://github.com/python/typeshed/pull/13272))

## 3.2.1.20241025 (2024-10-25)

WTForms: Form errors no longer use `None` as a special key ([#12877](https://github.com/python/typeshed/pull/12877))

This also fixes incorrect `error` attributes on `FieldList`/`FormField`

## 3.2.1.20241023 (2024-10-23)

WTForms: Fix incorrect `Form` constructor return type for pyright ([#12875](https://github.com/python/typeshed/pull/12875))

## 3.2.1.20241022 (2024-10-22)

Bump WTForms to ~= 3.2.1 ([#12867](https://github.com/python/typeshed/pull/12867))

Bump WTForms to 3.2.* ([#12865](https://github.com/python/typeshed/pull/12865))

Add missing `__all__` declarations

## 3.1.0.20240425 (2024-04-25)

Bump pyright to v1.1.360 ([#11810](https://github.com/python/typeshed/pull/11810))

## 3.1.0.20240311 (2024-03-11)

Use PEP 570 syntax in third party stubs ([#11554](https://github.com/python/typeshed/pull/11554))

## 3.1.0.20240301 (2024-03-01)

Fix invalid noqa comments and poorly formatted type ignores ([#11497](https://github.com/python/typeshed/pull/11497))

## 3.1.0.20240205 (2024-02-05)

A new shade of Black ([#11362](https://github.com/python/typeshed/pull/11362))

## 3.1.0.20240106 (2024-01-06)

Update typing_extensions imports in third-party stubs ([#11245](https://github.com/python/typeshed/pull/11245))

## 3.1.0.2 (2023-11-24)

Fix typos in docs and comments ([#11064](https://github.com/python/typeshed/pull/11064))

## 3.1.0.1 (2023-11-11)

third-party: make some protocol params pos-only ([#11006](https://github.com/python/typeshed/pull/11006))

## 3.1.0.0 (2023-10-12)

Bump WTForms to 3.1.* ([#10868](https://github.com/python/typeshed/pull/10868))

Co-authored-by: sobolevn <mail@sobolevn.me>

## 3.0.0.0 (2023-09-29)

Add stubs for WTForms ([#10557](https://github.com/python/typeshed/pull/10557))

Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

