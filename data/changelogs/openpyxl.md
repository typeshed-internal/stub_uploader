## [3.1.5.20270101](https://pypi.org/project/types-openpyxl/3.1.5.20270101/) (2027-01-01)

* Use `float | int` instead of `int | float` ([#17618](https://github.com/python/typeshed/pull/17618))

## [3.1.5.20261230](https://pypi.org/project/types-openpyxl/3.1.5.20261230/) (2026-12-30)

* Type comment authors and preserve the subclass on copy ([#17557](https://github.com/python/typeshed/pull/17557))

## [3.1.5.20261229](https://pypi.org/project/types-openpyxl/3.1.5.20261229/) (2026-12-29)

* Type standard and custom workbook properties ([#17532](https://github.com/python/typeshed/pull/17532))

* Annotate number, percentage and time inference helpers ([#17514](https://github.com/python/typeshed/pull/17514))

* Type formula translation and expose the origin coordinates ([#17515](https://github.com/python/typeshed/pull/17515))

* Include the workbook key in DefinedNameList.by_sheet() ([#17530](https://github.com/python/typeshed/pull/17530))

* Type worksheet formula references and array formula text ([#17543](https://github.com/python/typeshed/pull/17543))

## [3.1.5.20261227](https://pypi.org/project/types-openpyxl/3.1.5.20261227/) (2026-12-27)

* Use `float | int` instead of `int | float` ([#17499](https://github.com/python/typeshed/pull/17499))

    Enforce flake8-pyi `Y070`

## [3.1.5.20261223](https://pypi.org/project/types-openpyxl/3.1.5.20261223/) (2026-12-23)

* Allow chart anchor objects as well as cell addresses ([#17266](https://github.com/python/typeshed/pull/17266))

* Type the time and timedelta conversion helpers ([#17279](https://github.com/python/typeshed/pull/17279))

## [3.1.5.20261220](https://pypi.org/project/types-openpyxl/3.1.5.20261220/) (2026-12-20)

* Correct read-only worksheet cell types ([#16765](https://github.com/python/typeshed/pull/16765))

* Type worksheet Sequence descriptors ([#17194](https://github.com/python/typeshed/pull/17194))

* Type the series of each chart type ([#17195](https://github.com/python/typeshed/pull/17195))

* Type workbook and chartsheet Sequence descriptors ([#17196](https://github.com/python/typeshed/pull/17196))

* Accept read-only cell coordinates in DataValidation membership checks ([#17245](https://github.com/python/typeshed/pull/17245))

## [3.1.5.20261216](https://pypi.org/project/types-openpyxl/3.1.5.20261216/) (2026-12-16)

* Type formula token lists ([#17018](https://github.com/python/typeshed/pull/17018))

* Type ISO 8601 date conversions ([#17044](https://github.com/python/typeshed/pull/17044))

* Accept column-keyed dictionaries in Worksheet.append ([#16998](https://github.com/python/typeshed/pull/16998))

## [3.1.5.20261204](https://pypi.org/project/types-openpyxl/3.1.5.20261204/) (2026-12-04)

* Type worksheet cell range operations ([#16979](https://github.com/python/typeshed/pull/16979))

* Type from_excel() return type ([#16978](https://github.com/python/typeshed/pull/16978))

## [3.1.5.20261122](https://pypi.org/project/types-openpyxl/3.1.5.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [3.1.5.20261017](https://pypi.org/project/types-openpyxl/3.1.5.20261017/) (2026-10-17)

* Replace deprecated `typing.List` and friends ([#16527](https://github.com/python/typeshed/pull/16527))

## [3.1.5.20260827](https://pypi.org/project/types-openpyxl/3.1.5.20260827/) (2026-08-27)

* Add Series export ([#16210](https://github.com/python/typeshed/pull/16210))

## [3.1.5.20260807](https://pypi.org/project/types-openpyxl/3.1.5.20260807/) (2026-08-07)

* Run Pyrefly on typeshed stubs in CI ([#16155](https://github.com/python/typeshed/pull/16155))

## [3.1.5.20260724](https://pypi.org/project/types-openpyxl/3.1.5.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 3.1.5.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 3.1.5.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 3.1.5.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 3.1.5.20260402 (2026-04-02)

Update most test/lint dependencies ([#15582](https://github.com/python/typeshed/pull/15582))

Update mypy to 1.20.0 ([#15588](https://github.com/python/typeshed/pull/15588))

## 3.1.5.20260322 (2026-03-22)

Add `@type_check_only` to stub-only private classes in various third-party stubs ([#15535](https://github.com/python/typeshed/pull/15535))

## 3.1.5.20260316 (2026-03-16)

Fix `Final` literal values in various third-party stubs ([#15521](https://github.com/python/typeshed/pull/15521))

## 3.1.5.20250919 (2025-09-19)

[openpyxl] Fix stubs for openpyxl.descriptors.sequence.UniqueSequence.seq_types ([#14725](https://github.com/python/typeshed/pull/14725))

## 3.1.5.20250914 (2025-09-14)

Update mypy to 1.18.1 ([#14699](https://github.com/python/typeshed/pull/14699))

## 3.1.5.20250822 (2025-08-22)

Add __slots__ to third-party packages using stubdefaulter ([#14619](https://github.com/python/typeshed/pull/14619))

Add missing defaults to third-party stubs ([#14617](https://github.com/python/typeshed/pull/14617))

## 3.1.5.20250821 (2025-08-21)

Upgrade to mypy 1.17.1 ([#14598](https://github.com/python/typeshed/pull/14598))

## 3.1.5.20250809 (2025-08-09)

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 3.1.5.20250602 (2025-06-02)

Update mypy to 1.16.0 ([#14194](https://github.com/python/typeshed/pull/14194))

Co-authored-by: Sebastian Rittau <srittau@rittau.biz>
Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

[openpyxl] Remove unnecessary overload ([#14201](https://github.com/python/typeshed/pull/14201))

## 3.1.5.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

## 3.1.5.20250506 (2025-05-06)

Openpyxl: type cell values ([#13929](https://github.com/python/typeshed/pull/13929))

## 3.1.5.20250306 (2025-03-06)

Update tools versions in `stubtest` workflow ([#13582](https://github.com/python/typeshed/pull/13582))

## 3.1.5.20241225 (2024-12-25)

Add `__hash__` for a bunch of types that set it to None ([#13286](https://github.com/python/typeshed/pull/13286))

## 3.1.5.20241126 (2024-11-26)

openpyxl: `Cell | MergedCell` annotations ([#13092](https://github.com/python/typeshed/pull/13092))

## 3.1.5.20241114 (2024-11-14)

Support Writeable Zipfile on workbook.save ([#13009](https://github.com/python/typeshed/pull/13009))

## 3.1.5.20241025 (2024-10-25)

Fix linting issues ([#12898](https://github.com/python/typeshed/pull/12898))

Co-authored-by: pre-commit-ci[bot] <66853113+pre-commit-ci[bot]@users.noreply.github.com>

## 3.1.5.20241020 (2024-10-20)

Update mypy to 1.12.0 ([#12859](https://github.com/python/typeshed/pull/12859))

## 3.1.5.20240918 (2024-09-18)

`openpyxl`: fix `Worksheet.values` annotation ([#12674](https://github.com/python/typeshed/pull/12674))

## 3.1.5.20240822 (2024-08-22)

Using precise code for `pyright: ignore` and re-enabling various pyright tests ([#12576](https://github.com/python/typeshed/pull/12576))

## 3.1.5.20240819 (2024-08-19)

Forbid extremely long line lengths in non-autogenerated stubs ([#12537](https://github.com/python/typeshed/pull/12537))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 3.1.5.20240806 (2024-08-06)

Bump mypy to 1.11.1 ([#12463](https://github.com/python/typeshed/pull/12463))

## 3.1.5.20240719 (2024-07-19)

Openpyxl fixes for worksheet and image. ([#12363](https://github.com/python/typeshed/pull/12363))

Add dimensions for openpyxl Image. ([#12362](https://github.com/python/typeshed/pull/12362))

## 3.1.5.20240630 (2024-06-30)

Bump openpyxl to 3.1.5 ([#12238](https://github.com/python/typeshed/pull/12238))

## 3.1.4.20240626 (2024-06-26)

Copy `openpyxl`'s `Worksheet.__getitem__()` and `.__iter__()` to `ReadOnlyWorksheet` ([#12202](https://github.com/python/typeshed/pull/12202))

## 3.1.4.20240621 (2024-06-21)

[openpyxl] Update to 3.1.4 ([#12142](https://github.com/python/typeshed/pull/12142))

Also make sequence types generic

[openpyxl] Fix key of Worksheet.row_dimensions ([#12143](https://github.com/python/typeshed/pull/12143))

Closes: #11845

## 3.1.2.20240601 (2024-06-01)

pin `openpyxl` to 3.1.2 ([#12072](https://github.com/python/typeshed/pull/12072))

helps with #12059

## 3.1.0.20240428 (2024-04-28)

`openpyxl`: Use duck typing for workbook sheets ([#11718](https://github.com/python/typeshed/pull/11718))

## 3.1.0.20240425 (2024-04-25)

Bump pyright to v1.1.360 ([#11810](https://github.com/python/typeshed/pull/11810))

## 3.1.0.20240408 (2024-04-08)

openpyxl: Reduce false-positives in `Worksheet.__getitem__` ([#11717](https://github.com/python/typeshed/pull/11717))

## 3.1.0.20240402 (2024-04-02)

`openpyxl`: Add `_WorkbookChild` / `ReadOnlyWorksheet` / `Workbook` annotations ([#11677](https://github.com/python/typeshed/pull/11677))

## 3.1.0.20240331 (2024-03-31)

Remove bare Incomplete annotations in third-party stubs ([#11671](https://github.com/python/typeshed/pull/11671))

## 3.1.0.20240311 (2024-03-11)

Use PEP 570 syntax in third party stubs ([#11554](https://github.com/python/typeshed/pull/11554))

## 3.1.0.20240308 (2024-03-08)

`openpyxl`: Simpler leftover changes from the `microsoft/python-type-stubs` merge ([#11534](https://github.com/python/typeshed/pull/11534))

Add `@deprecated` decorator to `openpyxl` ([#11535](https://github.com/python/typeshed/pull/11535))

## 3.1.0.20240301 (2024-03-01)

Update `pyright` version to 1.1.350 ([#11501](https://github.com/python/typeshed/pull/11501))

If you're reading about this commit in an auto-generated changelog: this is an internal change that should have no impact on how these stubs are understood by static-analysis tools such as type checkers or IDEs

Fix invalid noqa comments and poorly formatted type ignores ([#11497](https://github.com/python/typeshed/pull/11497))

## 3.1.0.20240220 (2024-02-20)

openpyxl: Add stubtest allowlist entry ([#11449](https://github.com/python/typeshed/pull/11449))

Fixes #11448

## 3.1.0.20240205 (2024-02-05)

A new shade of Black ([#11362](https://github.com/python/typeshed/pull/11362))

## 3.1.0.20240106 (2024-01-06)

Bump various test dependencies ([#11249](https://github.com/python/typeshed/pull/11249))

Update typing_extensions imports in third-party stubs ([#11245](https://github.com/python/typeshed/pull/11245))

Remove Python 3.7 branches ([#11238](https://github.com/python/typeshed/pull/11238))

## 3.1.0.32 (2023-12-06)

openpyxl: Type styleable descriptors ([#11103](https://github.com/python/typeshed/pull/11103))

## 3.1.0.31 (2023-12-05)

Openpyxl: Various improvements ([#11092](https://github.com/python/typeshed/pull/11092))

## 3.1.0.30 (2023-12-02)

openpyxl: type `to_tree` methods ([#10967](https://github.com/python/typeshed/pull/10967))

## 3.1.0.29 (2023-11-30)

Use `ConvertibleToInt`/`ConvertibleToFloat` in many third-party stubs ([#11022](https://github.com/python/typeshed/pull/11022))

Note: this may make the latest version of certain stubs packages incompatible with older versions of mypy and pyright.

## 3.1.0.28 (2023-11-24)

Fix typos in docs and comments ([#11064](https://github.com/python/typeshed/pull/11064))

Third-party stubs: remove unused `type: ignore`s ([#11063](https://github.com/python/typeshed/pull/11063))

## 3.1.0.27 (2023-11-09)

Bump flake8-pyi to 23.11.0 ([#10997](https://github.com/python/typeshed/pull/10997))

## 3.1.0.26 (2023-11-04)

xml.etree: Fix `tag` param in `__init__` ([#10968](https://github.com/python/typeshed/pull/10968))

## 3.1.0.25 (2023-11-03)

openpyxl TypeGuards and comparison dunders ([#10962](https://github.com/python/typeshed/pull/10962))

openpyxl: Type usages of `PIL` and `zipfile` ([#10706](https://github.com/python/typeshed/pull/10706))

## 3.1.0.24 (2023-10-17)

openpyxl: Various minor improvements / previous PR fixes ([#10896](https://github.com/python/typeshed/pull/10896))

openpyxl: type `__iter__` dunders ([#10883](https://github.com/python/typeshed/pull/10883))

## 3.1.0.23 (2023-10-16)

Typed openpyxl colors descriptors ([#10882](https://github.com/python/typeshed/pull/10882))

## 3.1.0.22 (2023-10-04)

Type all `@property` in openpyxl ([#10787](https://github.com/python/typeshed/pull/10787))

## 3.1.0.21 (2023-10-02)

Remove redundant `NoReturn` union in openpyxl ([#10819](https://github.com/python/typeshed/pull/10819))

## 3.1.0.20 (2023-09-23)

Complete openpyxl metaclasses ([#10736](https://github.com/python/typeshed/pull/10736))

## 3.1.0.19 (2023-09-11)

openpyxl: Typed `from_tree` methods ([#10602](https://github.com/python/typeshed/pull/10602))

## 3.1.0.18 (2023-09-10)

openpyxl: CellRange: title should not be required ([#10688](https://github.com/python/typeshed/pull/10688))

Fixes #10682

## 3.1.0.17 (2023-08-15)

openpyxl: Class attributes set explicitly as another class' ([#10549](https://github.com/python/typeshed/pull/10549))

openpyxl: Make common alias for visibility literal string union ([#10562](https://github.com/python/typeshed/pull/10562))

Complete openpyxl title type annotations ([#10563](https://github.com/python/typeshed/pull/10563))

## 3.1.0.16 (2023-08-14)

Make `openpyxl` stubtest-complete ([#10570](https://github.com/python/typeshed/pull/10570))

## 3.1.0.15 (2023-07-20)

Add a few more upstream_repository URLs ([#10489](https://github.com/python/typeshed/pull/10489))

## 3.1.0.14 (2023-07-19)

Type openpyxl `functions` module and its usages ([#10322](https://github.com/python/typeshed/pull/10322))

## 3.1.0.13 (2023-06-24)

Bump pyright to 1.1.315 and fix openpyxl tests ([#10356](https://github.com/python/typeshed/pull/10356))

## 3.1.0.12 (2023-06-15)

Type openpyxl incomplete dunders ([#10313](https://github.com/python/typeshed/pull/10313))

## 3.1.0.11 (2023-06-14)

`openpyxl`: type `tagname`, `namespace` and `__doc__` ClassVar and params ([#10308](https://github.com/python/typeshed/pull/10308))

## 3.1.0.10 (2023-06-13)

Type all openpyxl constants ([#10312](https://github.com/python/typeshed/pull/10312))

## 3.1.0.9 (2023-06-12)

Complete openpyxl's nested descriptors ([#10298](https://github.com/python/typeshed/pull/10298))

## 3.1.0.8 (2023-05-15)

openpyxl: Type MetaSerialisable dunders ([#10170](https://github.com/python/typeshed/pull/10170))

Typed `Serialisable.__attrs__`, `Serialisable.__nested__`, `Serialisable.__elements__`, and `Serialisable.__namespaced__` ClassVars.

## 3.1.0.7 (2023-05-10)

Add `partial_stub` metadata field ([#10157](https://github.com/python/typeshed/pull/10157))

## 3.1.0.6 (2023-05-10)

[openpyxl] Complete base descriptors ([#10001](https://github.com/python/typeshed/pull/10001))

## 3.1.0.5 (2023-05-01)

Remove unnecessary F821 noqas ([#10123](https://github.com/python/typeshed/pull/10123))

## 3.1.0.4 (2023-04-13)

[openpyxl] Annotate _WorkbookChild.title property ([#10043](https://github.com/python/typeshed/pull/10043))

## 3.1.0.3 (2023-03-26)

Ran stubdefaulter for `stubs/openpyxl` ([#9946](https://github.com/python/typeshed/pull/9946))

## 3.1.0.2 (2023-03-24)

openpyxl: add baseline stubs for new modules ([#9921](https://github.com/python/typeshed/pull/9921))

## 3.1.0.1 (2023-03-24)

[openpyxl] Annotate Worksheet and other items ([#9892](https://github.com/python/typeshed/pull/9892))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 3.1.0.0 (2023-03-15)

[openpyxl] Update to 3.1, add more annotations ([#9875](https://github.com/python/typeshed/pull/9875))

Closes: #9644

## 3.0.4.7 (2023-02-21)

Improve `openpyxl` annotations ([#9764](https://github.com/python/typeshed/pull/9764))

Co-authored-by: ArnabRollin <iamarnab.phukan@gmail.com>
Co-authored-by: ArnabRollin <106329283+ArnabRollin@users.noreply.github.com>
Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 3.0.4.6 (2023-02-21)

Stubtest settings: change `ignore_missing_stub` default to `false` ([#9779](https://github.com/python/typeshed/pull/9779))

If you're reading about this commit from an autogenerated changelog entry, this should have no user-visible impact on how the stubs are interpreted by a type checker; it's just an internal change to how typeshed's tests work.

## 3.0.4.5 (2023-01-18)

Improve pre-commit config ([#9563](https://github.com/python/typeshed/pull/9563))

- Add a few more hooks. These are all very fast, and I've found them useful in other projects:
  - Autofixes:
    - `trailing-whitespace`: fixes trailing whitespace
    - `requirements-txt-fixer`: alphabetises items in `requirements.txt` files
    - `end-of-file-fixer`: makes sure every file ends with a single newline character
    - `mixed-line-ending`: Makes sure Windows users don't accidentally introduce CRLF line endings into a file that uses LF line endings
  - None-autofixes:
    - `check-yaml`: loads YAML files to validate syntax
    - `check-toml`: loads TOML files to validate syntax
    - `check-merge-conflict`: detects merge-conflict strings in files and blocks them from accidentally being committed
    - `check-case-conflict`: checks for files with names that would conflict on a case-insensitive filesystem like MacOS HFS+ or Windows FAT; blocks them from being committed.
  - Change the bot schedule to quarterly, to reduce noisy PRs
  - Change the `black` language target-version to Python 3.10, synching the setting here with the changes that were made to our `pyproject.toml` file in #7538

## 3.0.4.4 (2023-01-10)

openpyxl: Use "Incomplete" instead of "Any" ([#9488](https://github.com/python/typeshed/pull/9488))

## 3.0.4.3 (2022-12-03)

openpyxl stub: add open as an alias for load_workbook ([#9324](https://github.com/python/typeshed/pull/9324))

## 3.0.4.2 (2022-11-23)

Mark first argument of `__[get|set|del]attr__` as `str` ([#9245](https://github.com/python/typeshed/pull/9245))

## 3.0.4.1 (2022-11-09)

Annotate known magic-method return types ([#9131](https://github.com/python/typeshed/pull/9131))

## 3.0.4 (2022-06-06)

Always use `TypeAlias` when assigning to `Any` ([#8021](https://github.com/python/typeshed/pull/8021))

## 3.0.3 (2022-05-27)

`openpyxl`: annotate openpyxl.utils.cell stubs ([#7969](https://github.com/python/typeshed/pull/7969))

## 3.0.2 (2022-04-05)

Mark many attributes as read-only properties ([#7591](https://github.com/python/typeshed/pull/7591))

## 3.0.1 (2022-03-19)

Add mypy error codes to `type: ignore`s, remove unused ignores ([#7504](https://github.com/python/typeshed/pull/7504))

Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

## 3.0.0 (2022-03-07)

Add openpyxl stubs ([#6801](https://github.com/python/typeshed/pull/6801))

