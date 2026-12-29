## [0.32.1.20261229](https://pypi.org/project/types-httplib2/0.32.1.20261229/) (2026-12-29)

* Fix cache and redirect types ([#17503](https://github.com/python/typeshed/pull/17503))

    Signed-off-by: Emmanuel Ferdman <emmanuelferdman@gmail.com>

## [0.32.1.20261216](https://pypi.org/project/types-httplib2/0.32.1.20261216/) (2026-12-16)

* Replace FloatInt with proper types ([#17040](https://github.com/python/typeshed/pull/17040))

## [0.32.1.20261204](https://pypi.org/project/types-httplib2/0.32.1.20261204/) (2026-12-04)

* Replace all `FloatInt` arguments that have an `int` default ([#16964](https://github.com/python/typeshed/pull/16964))

## [0.32.1.20261122](https://pypi.org/project/types-httplib2/0.32.1.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [0.32.1.20261029](https://pypi.org/project/types-httplib2/0.32.1.20261029/) (2026-10-29)

* Bump httplib2 to 0.32.1 ([#16639](https://github.com/python/typeshed/pull/16639))

    Release: https://pypi.org/pypi/httplib2/0.32.1 \
    Homepage: https://github.com/httplib2/httplib2 \
    Repository: https://github.com/httplib2/httplib2 \
    Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/httplib2 \
    Diff: https://github.com/httplib2/httplib2/compare/v0.32.0...v0.32.1

    Stubsabot analysis of the diff between the two releases:
     - 0 public Python files have been added.
     - 0 files included in typeshed's stubs have been deleted.
     - 1 file included in typeshed's stubs has been modified or renamed: `httplib2/__init__.py`.
     - Total lines of Python code added: 2.
     - Total lines of Python code deleted: 2.

    If stubtest fails for this PR:
    - Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
    - Fix stubtest failures in another PR, then close this PR

    Co-authored-by: stubsabot <>

## [0.32.0.20260720](https://pypi.org/project/types-httplib2/0.32.0.20260720/) (2026-07-20)

* Update to 0.32.0 ([#16038](https://github.com/python/typeshed/pull/16038))

## 0.31.2.20260712 (2026-07-12)

Avoid class-scope name collisions in stubs ([#15994](https://github.com/python/typeshed/pull/15994))

Class members such as list, type, cursor, Model, and datetime shadow the builtins, classes, or modules referenced by nearby annotations. ty then resolves those annotations to Unknown, which can hide invalid calls in APIs including docker, sqlite3, psycopg2, Markdown, and requests.

Qualify shadowed builtins and use private aliases for colliding imports and classes. This removes 15 stdlib and 120 third-party collision diagnostics under ty 0.0.58, restores the affected public types, and fixes four existing psycopg2 type assertions.

## 0.31.2.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 0.31.2.20260402 (2026-04-02)

Update most test/lint dependencies ([#15582](https://github.com/python/typeshed/pull/15582))

## 0.31.2.20260125 (2026-01-25)

[stubsabot] Bump httplib2 to 0.31.2 ([#15318](https://github.com/python/typeshed/pull/15318))

## 0.31.1.20260115 (2026-01-15)

[httplib2] Update to 0.31.1 ([#15278](https://github.com/python/typeshed/pull/15278))

## 0.31.0.20250913 (2025-09-13)

[stubsabot] Bump httplib2 to 0.31.* ([#14698](https://github.com/python/typeshed/pull/14698))

## 0.30.0.20250831 (2025-08-31)

[httplib2] Update to 0.30.* ([#14665](https://github.com/python/typeshed/pull/14665))

## 0.22.0.20250622 (2025-06-22)

[httplib2] Improve stubs ([#14249](https://github.com/python/typeshed/pull/14249))

## 0.22.0.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

## 0.22.0.20250401 (2025-04-01)

Add `__all__` part 2 ([#13719](https://github.com/python/typeshed/pull/13719))

---------

Co-authored-by: Avasam <samuel.06@hotmail.com>

## 0.22.0.20241221 (2024-12-21)

Update to mypy 1.14 ([#13272](https://github.com/python/typeshed/pull/13272))

## 0.22.0.20240310 (2024-03-10)

Bump mypy to 1.9, add to json.encoder, small fixups ([#11549](https://github.com/python/typeshed/pull/11549))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 0.22.0.2 (2023-07-20)

Add an upstream_repository field to METADATA.toml ([#10487](https://github.com/python/typeshed/pull/10487))

Closes: #10478

## 0.22.0.1 (2023-03-27)

Add defaults for third-party stubs E-H ([#9954](https://github.com/python/typeshed/pull/9954))

## 0.22.0.0 (2023-03-22)

[stubsabot] Bump httplib2 to 0.22.* ([#9916](https://github.com/python/typeshed/pull/9916))

Release: https://pypi.org/pypi/httplib2/0.22.0
Homepage: https://github.com/httplib2/httplib2
Diff: https://github.com/httplib2/httplib2/compare/v0.21.0...v0.22.0

Stubsabot analysis of the diff between the two releases:
 - Total lines of Python code added: 21.
 - Total lines of Python code deleted: 5.

## 0.21.0.5 (2023-02-21)

Stubtest settings: change `ignore_missing_stub` default to `false` ([#9779](https://github.com/python/typeshed/pull/9779))

If you're reading about this commit from an autogenerated changelog entry, this should have no user-visible impact on how the stubs are interpreted by a type checker; it's just an internal change to how typeshed's tests work.

## 0.21.0.4 (2023-02-15)

Use `typing_extensions.Self` instead of `_typeshed.Self` ([#9702](https://github.com/python/typeshed/pull/9702))

## 0.21.0.3 (2023-01-18)

Replace `Any` with `Incomplete` in many places ([#9558](https://github.com/python/typeshed/pull/9558))

## 0.21.0.2 (2022-12-01)

Mark `httplib2` as complete ([#9311](https://github.com/python/typeshed/pull/9311))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 0.21.0.1 (2022-11-09)

Annotate known magic-method return types ([#9131](https://github.com/python/typeshed/pull/9131))

## 0.21.0.0 (2022-10-30)

[stubsabot] Bump httplib2 to 0.21.* ([#9038](https://github.com/python/typeshed/pull/9038))

Release: https://pypi.org/pypi/httplib2/0.21.0
Homepage: https://github.com/httplib2/httplib2
Diff: https://github.com/httplib2/httplib2/compare/v0.20.4...v0.21.0

Stubsabot analysis of the diff between the two releases:
 - Total lines of Python code added: 77.
 - Total lines of Python code deleted: 21.

If stubtest fails for this PR:
- Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
- Fix stubtest failures in another PR, then close this PR

Note that you will need to close and re-open the PR in order to trigger CI

Co-authored-by: stubsabot <>

## 0.20.4 (2022-03-29)

Remove unneeded `# noqa` comments, fix broken `# noqa` comments ([#7561](https://github.com/python/typeshed/pull/7561))

## 0.20.2 (2021-12-28)

Use PEP 585 syntax wherever possible ([#6717](https://github.com/python/typeshed/pull/6717))

## 0.20.1 (2021-11-26)

Add mypy error codes to '# type: ignore' comments ([#6379](https://github.com/python/typeshed/pull/6379))

## 0.20.0 (2021-11-08)

Update httplib version to 0.20.* ([#6256](https://github.com/python/typeshed/pull/6256))

## 0.19.1 (2021-10-12)

Add star to all non-0.1 versions ([#6146](https://github.com/python/typeshed/pull/6146))

