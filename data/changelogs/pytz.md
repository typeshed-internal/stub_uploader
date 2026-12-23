## [2026.6.0.20261223](https://pypi.org/project/types-pytz/2026.6.0.20261223/) (2026-12-23)

* Support calling country_timezones with a country code ([#17324](https://github.com/python/typeshed/pull/17324))

## [2026.6.0.20261217](https://pypi.org/project/types-pytz/2026.6.0.20261217/) (2026-12-17)

* Preserve TOML comments when stubsabot updates metadata ([#17202](https://github.com/python/typeshed/pull/17202))

    Normalize only incoming keyword arguments so tomlkit updates existing keys in place. Restore comments moved by earlier updates to peewee, pytz, and TensorFlow.

## [2026.6.0.20261216](https://pypi.org/project/types-pytz/2026.6.0.20261216/) (2026-12-16)

* Narrow DstTzInfo.dst by datetime argument ([#17150](https://github.com/python/typeshed/pull/17150))

## [2026.6.0.20261206](https://pypi.org/project/types-pytz/2026.6.0.20261206/) (2026-12-06)

* Correct fixed-offset timezone types ([#17032](https://github.com/python/typeshed/pull/17032))

## [2026.6.0.20261202](https://pypi.org/project/types-pytz/2026.6.0.20261202/) (2026-12-02)

* Replace FloatInt with float | int ([#16960](https://github.com/python/typeshed/pull/16960))

## [2026.6.0.20261122](https://pypi.org/project/types-pytz/2026.6.0.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [2026.6.0.20261031](https://pypi.org/project/types-pytz/2026.6.0.20261031/) (2026-10-31)

* Bump to 2026.6 ([#16654](https://github.com/python/typeshed/pull/16654))

## [2026.5.0.20261006](https://pypi.org/project/types-pytz/2026.5.0.20261006/) (2026-10-06)

* Bump to 2026.5 ([#16476](https://github.com/python/typeshed/pull/16476))

## [2026.4.0.20260926](https://pypi.org/project/types-pytz/2026.4.0.20260926/) (2026-09-26)

* Bump to 2026.4 ([#16440](https://github.com/python/typeshed/pull/16440))

## [2026.3.1.20260727](https://pypi.org/project/types-pytz/2026.3.1.20260727/) (2026-07-27)

* Bump to 2026.3.post1 ([#16091](https://github.com/python/typeshed/pull/16091))

## 2026.2.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 2026.2.0.20260506 (2026-05-06)

[stubsabot] Bump pytz to 2026.2 ([#15698](https://github.com/python/typeshed/pull/15698))

Release: https://pypi.org/pypi/pytz/2026.2
Homepage: http://pythonhosted.org/pytz
Repository: https://github.com/stub42/pytz
Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/pytz

If stubtest fails for this PR:
- Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
- Fix stubtest failures in another PR, then close this PR

Note that you will need to close and re-open the PR in order to trigger CI

Co-authored-by: stubsabot <>

## 2026.1.1.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 2026.1.1.20260402 (2026-04-02)

Update mypy to 1.20.0 ([#15588](https://github.com/python/typeshed/pull/15588))

## 2026.1.1.20260304 (2026-03-04)

[stubsabot] Bump pytz to 2026.1.post1 ([#15483](https://github.com/python/typeshed/pull/15483))

## 2025.2.0.20251108 (2025-11-08)

[pytz] Annotate parameter fill_iter ([#14989](https://github.com/python/typeshed/pull/14989))

## 2025.2.0.20250809 (2025-08-09)

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 2025.2.0.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

## 2025.2.0.20250326 (2025-03-26)

[stubsabot] Bump pytz to 2025.2 ([#13720](https://github.com/python/typeshed/pull/13720))

Add `__all__` ([#13704](https://github.com/python/typeshed/pull/13704))

## 2025.1.0.20250318 (2025-03-18)

Make BaseTzInfo inherited methods pos-only ([#13650](https://github.com/python/typeshed/pull/13650))

These methods are already positional-only in `datetime.tzinfo`. Leaving
them pos-or-kw fail stubtest when running with Python 3.13.

## 2025.1.0.20250204 (2025-02-04)

Bump pytz to 2025.1 ([#13449](https://github.com/python/typeshed/pull/13449))

## 2024.2.0.20241221 (2024-12-21)

Update to mypy 1.14 ([#13272](https://github.com/python/typeshed/pull/13272))

## 2024.2.0.20241003 (2024-10-03)

Fix: pytz: is_dst parameter ([#12723](https://github.com/python/typeshed/pull/12723))

## 2024.2.0.20240913 (2024-09-13)

[stubsabot] Bump pytz to 2024.2 ([#12639](https://github.com/python/typeshed/pull/12639))

## 2024.1.0.20240417 (2024-04-17)

Remove remaining bare `Incomplete`s ([#11768](https://github.com/python/typeshed/pull/11768))

Enable Y065

## 2024.1.0.20240203 (2024-02-03)

[stubsabot] Bump pytz to 2024.1 ([#11355](https://github.com/python/typeshed/pull/11355))

## 2023.4.0.20240130 (2024-01-30)

[stubsabot] Bump pytz to 2023.4 ([#11341](https://github.com/python/typeshed/pull/11341))

## 2023.3.1.1 (2023-09-20)

[pytz] Add BaseTzInfo private attributes ([#10733](https://github.com/python/typeshed/pull/10733))

## 2023.3.1.0 (2023-09-17)

[stubsabot] Bump pytz to 2023.3.post1 ([#10673](https://github.com/python/typeshed/pull/10673))

Release: https://pypi.org/pypi/pytz/2023.3.post1
Homepage: http://pythonhosted.org/pytz
Repository: https://github.com/stub42/pytz

## 2023.3.0.1 (2023-08-13)

Fill in all missing `upstream_repository` fields ([#10571](https://github.com/python/typeshed/pull/10571))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 2023.3.0.0 (2023-03-30)

[stubsabot] Bump pytz to 2023.3 ([#9984](https://github.com/python/typeshed/pull/9984))

## 2023.2.0.1 (2023-03-27)

Add default values for third-party stubs beginning with 'P' ([#9957](https://github.com/python/typeshed/pull/9957))

## 2023.2.0.0 (2023-03-26)

[stubsabot] Bump pytz to 2023.2 ([#9942](https://github.com/python/typeshed/pull/9942))

Release: https://pypi.org/pypi/pytz/2023.2
Homepage: http://pythonhosted.org/pytz

## 2022.7.1.2 (2023-02-22)

Update `Unused` parameters in `stubs/` ([#9704](https://github.com/python/typeshed/pull/9704))

* Update _Unused TypeAlias

* Update `object | None` params

* Replace unused `object` parameters with `Unused` alias

## 2022.7.1.1 (2023-02-21)

Stubtest settings: change `ignore_missing_stub` default to `false` ([#9779](https://github.com/python/typeshed/pull/9779))

If you're reading about this commit from an autogenerated changelog entry, this should have no user-visible impact on how the stubs are interpreted by a type checker; it's just an internal change to how typeshed's tests work.

## 2022.7.1.0 (2023-01-15)

[stubsabot] Bump pytz to 2022.7.1 ([#9540](https://github.com/python/typeshed/pull/9540))

Release: https://pypi.org/pypi/pytz/2022.7.1
Homepage: http://pythonhosted.org/pytz

## 2022.7.0.0 (2022-12-19)

[stubsabot] Bump pytz to 2022.7 ([#9383](https://github.com/python/typeshed/pull/9383))

## 2022.6.0.1 (2022-11-01)

Remove `pytz` from `pyright`s exclude ([#9041](https://github.com/python/typeshed/pull/9041))

## 2022.6.0.0 (2022-11-01)

[stubsabot] Bump pytz to 2022.6 ([#9049](https://github.com/python/typeshed/pull/9049))

Release: https://pypi.org/pypi/pytz/2022.6
Homepage: http://pythonhosted.org/pytz

If stubtest fails for this PR:
- Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
- Fix stubtest failures in another PR, then close this PR

Note that you will need to close and re-open the PR in order to trigger CI

Co-authored-by: stubsabot <>

## 2022.5.0.0 (2022-10-19)

[stubsabot] Bump pytz to 2022.5 ([#8926](https://github.com/python/typeshed/pull/8926))

Release: https://pypi.org/pypi/pytz/2022.5
Homepage: http://pythonhosted.org/pytz

If stubtest fails for this PR:
- Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
- Fix stubtest failures in another PR, then close this PR

Note that you will need to close and re-open the PR in order to trigger CI

Co-authored-by: stubsabot <>

## 2022.4.0.0 (2022-10-05)

[stubsabot] Bump pytz to 2022.4 ([#8848](https://github.com/python/typeshed/pull/8848))

Release: https://pypi.org/pypi/pytz/2022.4
Homepage: http://pythonhosted.org/pytz

If stubtest fails for this PR:
- Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
- Fix stubtest failures in another PR, then close this PR

Note that you will need to close and re-open the PR in order to trigger CI

Co-authored-by: stubsabot <>

## 2022.2.1.0 (2022-08-19)

[stubsabot] Bump pytz to 2022.2.1 ([#8564](https://github.com/python/typeshed/pull/8564))

Co-authored-by: stubsabot <>

## 2022.1.2 (2022-07-19)

Add missing third party modules ([#8321](https://github.com/python/typeshed/pull/8321))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>
Co-authored-by: hauntsaninja <>
Co-authored-by: pre-commit-ci[bot] <66853113+pre-commit-ci[bot]@users.noreply.github.com>

## 2022.1.1 (2022-06-26)

Check missing definitions for several packages ([#8167](https://github.com/python/typeshed/pull/8167))

Co-authored-by: hauntsaninja <>

## 2022.1.0 (2022-06-21)

[stubsabot] Bump pytz to 2022.1 ([#8121](https://github.com/python/typeshed/pull/8121))

Co-authored-by: hauntsaninja <>

## 2021.3.8 (2022-05-07)

Import generics from standard modules in all third-party stubs ([#7791](https://github.com/python/typeshed/pull/7791))

## 2021.3.7 (2022-04-27)

Drop Python 2 support in third-party stubs ([#7703](https://github.com/python/typeshed/pull/7703))

## 2021.3.6 (2022-03-19)

pytz: utcoffset only returns None if dt is None ([#7510](https://github.com/python/typeshed/pull/7510))

## 2021.3.5 (2022-02-13)

Fix argument types of pytz.tzinfo.StaticTzInfo ([#7184](https://github.com/python/typeshed/pull/7184))

The argument is_dst of the functions StaticTzInfo.localize and
StaticTzInfo.normalize are ignored, and only present for compatibility with
DstTzInfo. The functions in DstTzInfo also accepts None, so for compatibility,
StaticTzInfo should accept them as well.

[^1] https://github.com/stub42/pytz/blob/2ed682a7c4079042f50975970fc4f503c8450058/src/pytz/tzinfo.py#L112

## 2021.3.3 (2021-12-14)

Add abstract methods to BaseTzInfo ([#6579](https://github.com/python/typeshed/pull/6579))

While these abstract methods don't exist at runtime, all sub-classes of
BaseTzInfo implement them. It can be useful to annotate variables with
BaseTzInfo and being able to call these methods on it.

## 2021.3.2 (2021-12-09)

pytz: rework stubs ([#6551](https://github.com/python/typeshed/pull/6551))

## 2021.3.1 (2021-11-23)

Reduce use of deprecated `typing` aliases ([#6358](https://github.com/python/typeshed/pull/6358))

## 2021.3.0 (2021-10-12)

Add star to all non-0.1 versions ([#6146](https://github.com/python/typeshed/pull/6146))

