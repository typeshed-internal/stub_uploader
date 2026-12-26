## [4.1.0.20261226](https://pypi.org/project/types-pyflakes/4.1.0.20261226/) (2026-12-26)

* Add `Final` annotation to `VALID_CONVERSIONS` ([#17460](https://github.com/python/typeshed/pull/17460))

## [4.1.0.20261218](https://pypi.org/project/types-pyflakes/4.1.0.20261218/) (2026-12-18)

* Bump pyflakes to 4.1.* ([#17209](https://github.com/python/typeshed/pull/17209))

    Release: https://pypi.org/pypi/pyflakes/4.1.0 \
    Homepage: https://github.com/PyCQA/pyflakes \
    Repository: https://github.com/PyCQA/pyflakes \
    Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/pyflakes \
    Diff: https://github.com/PyCQA/pyflakes/compare/4.0.3...4.1.0

    Stubsabot analysis of the diff between the two releases:
     - 0 public Python files have been added.
     - 0 files included in typeshed's stubs have been deleted.
     - 2 files included in typeshed's stubs have been modified or renamed: `pyflakes/__init__.py`, `pyflakes/checker.py`.
     - Total lines of Python code added: 50.
     - Total lines of Python code deleted: 48.

    If stubtest fails for this PR:
    - Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
    - Fix stubtest failures in another PR, then close this PR

    Co-authored-by: stubsabot <>

## [4.0.0.20261216](https://pypi.org/project/types-pyflakes/4.0.0.20261216/) (2026-12-16)

* Bump pyflakes to 4.0.* ([#16432](https://github.com/python/typeshed/pull/16432))

    Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

## [3.4.0.20261117](https://pypi.org/project/types-pyflakes/3.4.0.20261117/) (2026-11-17)

* getCommonAncestor can return None ([#16833](https://github.com/python/typeshed/pull/16833))

## [3.4.0.20260724](https://pypi.org/project/types-pyflakes/3.4.0.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 3.4.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 3.4.0.20260508 (2026-05-08)

Drop 3.9 support for third-party packages ([#15707](https://github.com/python/typeshed/pull/15707))

Inline some unnecessary type aliases

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 3.4.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 3.4.0.20250701 (2025-07-01)

Bump pyflakes to 3.4.* ([#14316](https://github.com/python/typeshed/pull/14316))

## 3.3.2.20250511 (2025-05-11)

Support Python 3.14 ([#13957](https://github.com/python/typeshed/pull/13957))

## 3.3.2.20250429 (2025-04-29)

Complete `pyflakes` ([#13848](https://github.com/python/typeshed/pull/13848))

## 3.3.2.20250402 (2025-04-02)

[pyflakes] Update to 3.3.2 ([#13756](https://github.com/python/typeshed/pull/13756))

## 3.3.0.20250401 (2025-04-01)

[pyflakes] Update to 3.3.* ([#13745](https://github.com/python/typeshed/pull/13745))

## 3.2.0.20240813 (2024-08-13)

Use Generator instead of Iterator for 3rd-party context managers ([#12481](https://github.com/python/typeshed/pull/12481))

## 3.2.0.20240515 (2024-05-15)

[pyflakes] add backwards compatibility module ([#11910](https://github.com/python/typeshed/pull/11910))

## 3.2.0.20240106 (2024-01-06)

[stubsabot] Bump pyflakes to 3.2.* ([#11252](https://github.com/python/typeshed/pull/11252))

Release: https://pypi.org/pypi/pyflakes/3.2.0
Homepage: https://github.com/PyCQA/pyflakes
Repository: https://github.com/PyCQA/pyflakes
Diff: https://github.com/PyCQA/pyflakes/compare/3.1.0...3.2.0

Stubsabot analysis of the diff between the two releases:
 - 0 public Python files have been added.
 - 0 files included in typeshed's stubs have been deleted.
 - 2 files included in typeshed's stubs have been modified or renamed: `pyflakes/__init__.py`, `pyflakes/checker.py`.
 - Total lines of Python code added: 20.
 - Total lines of Python code deleted: 1.

Update typing_extensions imports in third-party stubs ([#11245](https://github.com/python/typeshed/pull/11245))

Remove Python 3.7 branches ([#11238](https://github.com/python/typeshed/pull/11238))

## 3.1.0.1 (2023-11-24)

Third-party stubs: remove unused `type: ignore`s ([#11063](https://github.com/python/typeshed/pull/11063))

## 3.1.0.0 (2023-07-31)

Update pyflakes stubs for v3.1.* ([#10518](https://github.com/python/typeshed/pull/10518))

## 3.0.0.5 (2023-07-20)

Add an upstream_repository field to METADATA.toml ([#10487](https://github.com/python/typeshed/pull/10487))

Closes: #10478

## 3.0.0.4 (2023-05-10)

Add `partial_stub` metadata field ([#10157](https://github.com/python/typeshed/pull/10157))

## 3.0.0.3 (2023-03-27)

Add default values for third-party stubs beginning with 'P' ([#9957](https://github.com/python/typeshed/pull/9957))

## 3.0.0.2 (2023-02-21)

Stubtest settings: change `ignore_missing_stub` default to `false` ([#9779](https://github.com/python/typeshed/pull/9779))

If you're reading about this commit from an autogenerated changelog entry, this should have no user-visible impact on how the stubs are interpreted by a type checker; it's just an internal change to how typeshed's tests work.

## 3.0.0.1 (2022-11-25)

pyflakes: fix stubtest ([#9273](https://github.com/python/typeshed/pull/9273))

Fixes #9272

## 3.0.0.0 (2022-11-24)

Bump pyflakes to 3.0.* ([#9264](https://github.com/python/typeshed/pull/9264))

Release: https://pypi.org/pypi/pyflakes/3.0.0
Homepage: https://github.com/PyCQA/pyflakes
Diff: https://github.com/PyCQA/pyflakes/compare/2.5.0...3.0.0

Stubsabot analysis of the diff between the two releases:
 - 0 public Python files have been added.
 - 0 files included in typeshed's stubs have been deleted.
 - 4 files included in typeshed's stubs have been modified or renamed: `pyflakes/__init__.py`, `pyflakes/api.py`, `pyflakes/checker.py`, `pyflakes/messages.py`.
 - Total lines of Python code added: 80.
 - Total lines of Python code deleted: 446.

Co-authored-by: AlexWaygood <alex.waygood@gmail.com>

## 2.5.0 (2022-08-05)

Bump pyflakes to 2.5.* ([#8495](https://github.com/python/typeshed/pull/8495))

## 2.4.3 (2022-07-12)

Import `Match` and `Pattern` from `re`, not `typing` ([#8277](https://github.com/python/typeshed/pull/8277))

## 2.4.2 (2022-04-20)

Use `TypeAlias` for type aliases where possible, part II ([#7667](https://github.com/python/typeshed/pull/7667))

## 2.4.1 (2022-04-16)

Use `TypeAlias` where possible for type aliases ([#7630](https://github.com/python/typeshed/pull/7630))

## 2.4.0 (2022-02-11)

Add stubs for pyflakes ([#7175](https://github.com/python/typeshed/pull/7175))

