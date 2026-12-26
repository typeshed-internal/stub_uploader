## [4.9.0.20261226](https://pypi.org/project/types-pexpect/4.9.0.20261226/) (2026-12-26)

* Preserve the spawn subclass and line type in with blocks and iteration ([#17423](https://github.com/python/typeshed/pull/17423))

## [4.9.0.20261205](https://pypi.org/project/types-pexpect/4.9.0.20261205/) (2026-12-05)

* Replace FloatInt with float | int ([#16996](https://github.com/python/typeshed/pull/16996))

## [4.9.0.20261204](https://pypi.org/project/types-pexpect/4.9.0.20261204/) (2026-12-04)

* Replace all `FloatInt` arguments that have an `int` default ([#16964](https://github.com/python/typeshed/pull/16964))

## [4.9.0.20261122](https://pypi.org/project/types-pexpect/4.9.0.20261122/) (2026-11-22)

* Annotate send, sendline, write and writelines consistently ([#16875](https://github.com/python/typeshed/pull/16875))

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## 4.9.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 4.9.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 4.9.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 4.9.0.20260127 (2026-01-27)

[pexpect] Accept `dict` for `env` parameter, not just `os.environ` ([#15270](https://github.com/python/typeshed/pull/15270))

## 4.9.0.20250916 (2025-09-16)

[pexpect] SpawnBase.delayafterread is allowed to be None ([#14728](https://github.com/python/typeshed/pull/14728))

## 4.9.0.20250809 (2025-08-09)

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 4.9.0.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

## 4.9.0.20241208 (2024-12-08)

Correct `exitstatus` type ([#13216](https://github.com/python/typeshed/pull/13216))

## 4.9.0.20240806 (2024-08-06)

Bump mypy to 1.11.1 ([#12463](https://github.com/python/typeshed/pull/12463))

## 4.9.0.20240311 (2024-03-11)

Use PEP 570 syntax in third party stubs ([#11554](https://github.com/python/typeshed/pull/11554))

## 4.9.0.20240207 (2024-02-07)

Bump pexpect to 4.9 ([#11287](https://github.com/python/typeshed/pull/11287))

## 4.8.0.20240106 (2024-01-06)

Fix timeout argument on pexpect spawn class constructor ([#11239](https://github.com/python/typeshed/pull/11239)) ([#11240](https://github.com/python/typeshed/pull/11240))

## 4.8.0.20240105 (2024-01-05)

fix pexpect delaybeforesend_type ([#11221](https://github.com/python/typeshed/pull/11221))

## 4.8.0.2 (2023-11-10)

Support for pexpect.spawn(..., logfile=sys.stdout) ([#10976](https://github.com/python/typeshed/pull/10976))

## 4.8.0.1 (2023-08-13)

Fill in all missing `upstream_repository` fields ([#10571](https://github.com/python/typeshed/pull/10571))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 4.8.0.0 (2023-06-21)

Add pexpect stubs ([#10300](https://github.com/python/typeshed/pull/10300))

