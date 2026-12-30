## [0.13.2.20261230](https://pypi.org/project/types-seaborn/0.13.2.20261230/) (2026-12-30)

* Return Colormap from mpl_palette(as_cmap=True) ([#17501](https://github.com/python/typeshed/pull/17501))

* Accept a list of markers in `lmplot` and a float `dodge` in `pointplot` ([#17420](https://github.com/python/typeshed/pull/17420))

## [0.13.2.20261217](https://pypi.org/project/types-seaborn/0.13.2.20261217/) (2026-12-17)

* Accept a `Colormap` palette in categorical plots ([#16590](https://github.com/python/typeshed/pull/16590))

## [0.13.2.20261204](https://pypi.org/project/types-seaborn/0.13.2.20261204/) (2026-12-04)

* Replace all `FloatInt` arguments that have an `int` default ([#16964](https://github.com/python/typeshed/pull/16964))

## [0.13.2.20261122](https://pypi.org/project/types-seaborn/0.13.2.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [0.13.2.20261115](https://pypi.org/project/types-seaborn/0.13.2.20261115/) (2026-11-15)

* Use Literal for figure orientation arguments ([#16716](https://github.com/python/typeshed/pull/16716))

## [0.13.2.20261113](https://pypi.org/project/types-seaborn/0.13.2.20261113/) (2026-11-13)

* Partially replace `complex` with `complex | float | int` ([#16743](https://github.com/python/typeshed/pull/16743))

    In places where all three are accepted.

## [0.13.2.20261107](https://pypi.org/project/types-seaborn/0.13.2.20261107/) (2026-11-07)

* Fix misspelled `orientation` default in `Plot.save`/`Plotter.save` ([#16714](https://github.com/python/typeshed/pull/16714))

## [0.13.2.20261006](https://pypi.org/project/types-seaborn/0.13.2.20261006/) (2026-10-06)

* Enable Ruff rule RUF036 ([#16477](https://github.com/python/typeshed/pull/16477))

    Co-authored-by: pre-commit-ci[bot] <66853113+pre-commit-ci[bot]@users.noreply.github.com>

## [0.13.2.20260728](https://pypi.org/project/types-seaborn/0.13.2.20260728/) (2026-07-28)

* Use optional-dependencies for third-party packages ([#16089](https://github.com/python/typeshed/pull/16089))

## [0.13.2.20260724](https://pypi.org/project/types-seaborn/0.13.2.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 0.13.2.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 0.13.2.20260509 (2026-05-09)

Reenable ruff rules UP035, UP036, remove RUF100 ([#15715](https://github.com/python/typeshed/pull/15715))

## 0.13.2.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 0.13.2.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 0.13.2.20260402 (2026-04-02)

Rename `requires` to `dependencies` in METADATA files ([#15594](https://github.com/python/typeshed/pull/15594))

Update most test/lint dependencies ([#15582](https://github.com/python/typeshed/pull/15582))

## 0.13.2.20251221 (2025-12-21)

Change whis type to support tuple ([#15156](https://github.com/python/typeshed/pull/15156))

## 0.13.2.20251214 (2025-12-14)

[seaborn] Unpin pandas-stubs ([#15135](https://github.com/python/typeshed/pull/15135))

## 0.13.2.20251203 (2025-12-03)

Pin dependencies on pandas-stubs to < 2.3.3.251201 ([#15100](https://github.com/python/typeshed/pull/15100))

## 0.13.2.20250914 (2025-09-14)

Update mypy to 1.18.1 ([#14699](https://github.com/python/typeshed/pull/14699))

## 0.13.2.20250809 (2025-08-09)

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 0.13.2.20250728 (2025-07-28)

Remove pytype workarounds from third-party stubs ([#14471](https://github.com/python/typeshed/pull/14471))

## 0.13.2.20250727 (2025-07-27)

seaborn: improve the matrix module ([#14464](https://github.com/python/typeshed/pull/14464))

## 0.13.2.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

## 0.13.2.20250111 (2025-01-11)

Officially drop Python 3.8 support ([#13386](https://github.com/python/typeshed/pull/13386))

## 0.13.2.20241204 (2024-12-04)

Fix todo in seaborn algorithms ([#13186](https://github.com/python/typeshed/pull/13186))

## 0.13.2.20241112 (2024-11-12)

Remove numpy pins from several stubs ([#12993](https://github.com/python/typeshed/pull/12993))

## 0.13.2.20241003 (2024-10-03)

Support environment markers in requires fields ([#12711](https://github.com/python/typeshed/pull/12711))

## 0.13.2.20240820 (2024-08-20)

Pin numpy in various stubs ([#12554](https://github.com/python/typeshed/pull/12554))

## 0.13.2.20240813 (2024-08-13)

Use Generator instead of Iterator for 3rd-party context managers ([#12481](https://github.com/python/typeshed/pull/12481))

## 0.13.2.20240804 (2024-08-04)

Remove numpy version pin for several stubs([#12476](https://github.com/python/typeshed/pull/12476))

## 0.13.2.20240618 (2024-06-18)

Pin various stubs to numpy to < 2 ([#12152](https://github.com/python/typeshed/pull/12152))

Fixes #12146

## 0.13.2.20240417 (2024-04-17)

Remove remaining bare `Incomplete`s ([#11768](https://github.com/python/typeshed/pull/11768))

Enable Y065

## 0.13.2.20240311 (2024-03-11)

Use PEP 570 syntax in third party stubs ([#11554](https://github.com/python/typeshed/pull/11554))

## 0.13.2.20240310 (2024-03-10)

Bump mypy to 1.9, add to json.encoder, small fixups ([#11549](https://github.com/python/typeshed/pull/11549))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 0.13.2.20240205 (2024-02-05)

A new shade of Black ([#11362](https://github.com/python/typeshed/pull/11362))

## 0.13.2.20240130 (2024-01-30)

[stubsabot] Bump seaborn to 0.13.2 ([#11317](https://github.com/python/typeshed/pull/11317))

## 0.13.1.20240115 (2024-01-15)

seaborn: Update and complete the relational module ([#11214](https://github.com/python/typeshed/pull/11214))

## 0.13.0.20240106 (2024-01-06)

Update typing_extensions imports in third-party stubs ([#11245](https://github.com/python/typeshed/pull/11245))

## 0.13.0.20240101 (2024-01-01)

Pin seaborn to 0.13.0 ([#11213](https://github.com/python/typeshed/pull/11213))

Closes #11212

## 0.13.0.8 (2023-12-19)

seaborn: Complete the categorical module ([#11170](https://github.com/python/typeshed/pull/11170))

## 0.13.0.7 (2023-12-11)

seaborn: complete the distributions module ([#11131](https://github.com/python/typeshed/pull/11131))

seaborn: mark simple deprecations ([#11130](https://github.com/python/typeshed/pull/11130))

## 0.13.0.6 (2023-12-05)

seaborn: complete and fix axisgrid module ([#11096](https://github.com/python/typeshed/pull/11096))

## 0.13.0.5 (2023-11-24)

Fix typos in docs and comments ([#11064](https://github.com/python/typeshed/pull/11064))

Third-party stubs: remove unused `type: ignore`s ([#11063](https://github.com/python/typeshed/pull/11063))

## 0.13.0.4 (2023-11-22)

seaborn: fix and complete `seaborn.regression` ([#11043](https://github.com/python/typeshed/pull/11043))

## 0.13.0.3 (2023-11-16)

Complete `seaborn` stubs and mark as strict ([#10974](https://github.com/python/typeshed/pull/10974))

## 0.13.0.2 (2023-11-09)

Bump flake8-pyi to 23.11.0 ([#10997](https://github.com/python/typeshed/pull/10997))

## 0.13.0.1 (2023-11-07)

[seaborn] Add upstream_repository field ([#10982](https://github.com/python/typeshed/pull/10982))

## 0.13.0.0 (2023-10-29)

Add seaborn stubs ([#10721](https://github.com/python/typeshed/pull/10721))

