## [4.0.1.20261230](https://pypi.org/project/types-oauthlib/4.0.1.20261230/) (2026-12-30)

* Fix token type, `filter_oauth_params` and `token_types` ([#17478](https://github.com/python/typeshed/pull/17478))

* Preserve values in CaseInsensitiveDict lookups and updates ([#17381](https://github.com/python/typeshed/pull/17381))

## [4.0.1.20261226](https://pypi.org/project/types-oauthlib/4.0.1.20261226/) (2026-12-26)

* Annotate oauth1.rfc5849 errors and base endpoints ([#17416](https://github.com/python/typeshed/pull/17416))

* Fix callable types in device authorization endpoints ([#17403](https://github.com/python/typeshed/pull/17403))

* Allow None from RequestValidator.get_code_challenge ([#17480](https://github.com/python/typeshed/pull/17480))

* Replace FloatInt with float | int ([#17455](https://github.com/python/typeshed/pull/17455))

## [4.0.1.20261217](https://pypi.org/project/types-oauthlib/4.0.1.20261217/) (2026-12-17)

* Bump oauthlib to 4.0.1 ([#16679](https://github.com/python/typeshed/pull/16679))

    Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

## [4.0.0.20261122](https://pypi.org/project/types-oauthlib/4.0.0.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [4.0.0.20261107](https://pypi.org/project/types-oauthlib/4.0.0.20261107/) (2026-11-07)

* Add GrantTypeBase.custom_validators ([#16711](https://github.com/python/typeshed/pull/16711))

## [4.0.0.20261102](https://pypi.org/project/types-oauthlib/4.0.0.20261102/) (2026-11-02)

* Pin the oauthlib stub target to 4.0.0 ([#16676](https://github.com/python/typeshed/pull/16676))

## [4.0.0.20261018](https://pypi.org/project/types-oauthlib/4.0.0.20261018/) (2026-10-18)

* Upgrade 4.0.* ([#16479](https://github.com/python/typeshed/pull/16479))

## [3.3.0.20260724](https://pypi.org/project/types-oauthlib/3.3.0.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 3.3.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 3.3.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 3.3.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 3.3.0.20260324 (2026-03-24)

[oauthlib] Use Incomplete instead of Any ([#15547](https://github.com/python/typeshed/pull/15547))

## 3.3.0.20250822 (2025-08-22)

Add __slots__ to third-party packages using stubdefaulter ([#14619](https://github.com/python/typeshed/pull/14619))

## 3.3.0.20250814 (2025-08-14)

[oauthlib] Fix create_token_response() body argument type ([#14570](https://github.com/python/typeshed/pull/14570))

## 3.3.0.20250809 (2025-08-09)

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 3.3.0.20250708 (2025-07-08)

[oauthlib] Add missing stubs ([#14301](https://github.com/python/typeshed/pull/14301))

[oauthlib] Fix type on body argument of oauthlib.oauth1.Client.sign() ([#14295](https://github.com/python/typeshed/pull/14295))

## 3.3.0.20250703 (2025-07-03)

Make Mapping.get(default) more constrained ([#14360](https://github.com/python/typeshed/pull/14360))

## 3.3.0.20250622 (2025-06-22)

Bump oauthlib to 3.3.* ([#14300](https://github.com/python/typeshed/pull/14300))

## 3.2.0.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

## 3.2.0.20250514 (2025-05-14)

Improve `oauthlib.oauth2.rfc6749` ([#13965](https://github.com/python/typeshed/pull/13965))

Improve `oauthlib.openid.connect.core` ([#13966](https://github.com/python/typeshed/pull/13966))

## 3.2.0.20250408 (2025-04-08)

Improve `oauthlib.oauth2.rfc6749` ([#13793](https://github.com/python/typeshed/pull/13793))

Improve `oauthlib` ([#13794](https://github.com/python/typeshed/pull/13794))

## 3.2.0.20250403 (2025-04-03)

Improve stubs for `oauthlib.oauth2.rfc6749` ([#13752](https://github.com/python/typeshed/pull/13752))

## 3.2.0.20250401 (2025-04-01)

Improve `oauthlib.common` ([#13744](https://github.com/python/typeshed/pull/13744))

## 3.2.0.20240806 (2024-08-06)

Bump mypy to 1.11.1 ([#12463](https://github.com/python/typeshed/pull/12463))

## 3.2.0.20240217 (2024-02-17)

oauthlib: Fix annotations for `oauthlib.oauth2.RequestValidator` ([#11417](https://github.com/python/typeshed/pull/11417))

## 3.2.0.20240124 (2024-01-24)

[oauthlib] Fix return types of `Client` methods ([#9908](https://github.com/python/typeshed/pull/9908))

## 3.2.0.20240105 (2024-01-05)

Add support for the refresh_token grant type (RefreshTokenGrant) (#11… ([#11206](https://github.com/python/typeshed/pull/11206))

Add support for the refresh_token grant type (RefreshTokenGrant).

## 3.2.0.10 (2023-09-18)

oauthlib: Update types for RequestValidator to match implementation ([#10725](https://github.com/python/typeshed/pull/10725))

## 3.2.0.9 (2023-07-20)

Add an upstream_repository field to METADATA.toml ([#10487](https://github.com/python/typeshed/pull/10487))

Closes: #10478

## 3.2.0.8 (2023-05-10)

Add `partial_stub` metadata field ([#10157](https://github.com/python/typeshed/pull/10157))

## 3.2.0.7 (2023-03-27)

Add defaults for third-party stubs M-O ([#9956](https://github.com/python/typeshed/pull/9956))

## 3.2.0.6 (2023-03-11)

[oauthlib] Add types in oauth1/rfc5849/request_validator.pyi ([#9844](https://github.com/python/typeshed/pull/9844))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 3.2.0.5 (2023-02-23)

Remove unused `type: ignore` comments ([#9801](https://github.com/python/typeshed/pull/9801))

## 3.2.0.4 (2023-02-21)

Stubtest settings: change `ignore_missing_stub` default to `false` ([#9779](https://github.com/python/typeshed/pull/9779))

If you're reading about this commit from an autogenerated changelog entry, this should have no user-visible impact on how the stubs are interpreted by a type checker; it's just an internal change to how typeshed's tests work.

## 3.2.0.3 (2023-01-18)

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

## 3.2.0.2 (2023-01-18)

Replace `Any` with `Incomplete` in many places ([#9558](https://github.com/python/typeshed/pull/9558))

## 3.2.0.1 (2022-11-23)

Mark first argument of `__[get|set|del]attr__` as `str` ([#9245](https://github.com/python/typeshed/pull/9245))

## 3.2.0 (2022-06-18)

Bump oauthlib to 3.2.* ([#8081](https://github.com/python/typeshed/pull/8081))

## 3.1.5 (2021-12-28)

Use PEP 585 syntax wherever possible ([#6717](https://github.com/python/typeshed/pull/6717))

## 3.1.4 (2021-11-18)

Revert "do not use mypy-specific syntax in '# type: ignore' comments" ([#6338](https://github.com/python/typeshed/pull/6338))

## 3.1.3 (2021-10-12)

Add star to all non-0.1 versions ([#6146](https://github.com/python/typeshed/pull/6146))

## 3.1.2 (2021-08-29)

do not use mypy-specific syntax in '# type: ignore' comments ([#5953](https://github.com/python/typeshed/pull/5953))

