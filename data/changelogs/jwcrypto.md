## [1.6.4.20261217](https://pypi.org/project/types-jwcrypto/1.6.4.20261217/) (2026-12-17)

* Bump jwcrypto to 1.6.4 ([#16898](https://github.com/python/typeshed/pull/16898))

    Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

## [1.6.1.20260928](https://pypi.org/project/types-jwcrypto/1.6.1.20260928/) (2026-09-28)

* Bump jwcrypto to 1.6.1 ([#16397](https://github.com/python/typeshed/pull/16397))

    Release: https://pypi.org/pypi/jwcrypto/1.6.1 \
    Homepage: https://github.com/latchset/jwcrypto \
    Repository: https://github.com/latchset/jwcrypto \
    Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/jwcrypto \
    Diff: https://github.com/latchset/jwcrypto/compare/v1.6.0...v1.6.1

    Stubsabot analysis of the diff between the two releases:
     - 0 public Python files have been added.
     - 0 files included in typeshed's stubs have been deleted.
     - 3 files included in typeshed's stubs have been modified or renamed: `jwcrypto/jwk.py`, `jwcrypto/jwt.py`, `jwcrypto/version.py`.
     - Total lines of Python code added: 28.
     - Total lines of Python code deleted: 29.

    If stubtest fails for this PR:
    - Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
    - Fix stubtest failures in another PR, then close this PR

    Note that you will need to close and re-open the PR in order to trigger CI

## [1.6.0.20260903](https://pypi.org/project/types-jwcrypto/1.6.0.20260903/) (2026-09-03)

* Bump jwcrypto to 1.6.0 ([#16337](https://github.com/python/typeshed/pull/16337))

## [1.5.9.20260901](https://pypi.org/project/types-jwcrypto/1.5.9.20260901/) (2026-09-01)

* Update to 1.5.9 ([#16306](https://github.com/python/typeshed/pull/16306))

## [1.5.8.20260720](https://pypi.org/project/types-jwcrypto/1.5.8.20260720/) (2026-07-20)

* Update to 1.5.8 ([#16039](https://github.com/python/typeshed/pull/16039))

## 1.5.7.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 1.5.7.20260513 (2026-05-13)

[jwcrypto] Add `JWK.__hash__` and another `__init__` overload ([#15782](https://github.com/python/typeshed/pull/15782))

## 1.5.7.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 1.5.7.20260409 (2026-04-09)

[jwcrypto] Update to 1.5.7 ([#15633](https://github.com/python/typeshed/pull/15633))

* Replace some ABCs with concrete types or protocols.
* Use `LiteralString` in some instances.

## 1.5.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 1.5.0.20260402 (2026-04-02)

Rename `requires` to `dependencies` in METADATA files ([#15594](https://github.com/python/typeshed/pull/15594))

## 1.5.0.20251102 (2025-11-02)

[jwcrypto] Work around stubtest issues ([#14961](https://github.com/python/typeshed/pull/14961))

See https://github.com/python/mypy/issues/20160 for details.

Closes: #14893

---------

Co-authored-by: Semyon Moroz <donbarbos@proton.me>

## 1.5.0.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

## 1.5.0.20250514 (2025-05-14)

jwcrypto: Fix export_to_pem password argument ([#14037](https://github.com/python/typeshed/pull/14037))

## 1.5.0.20250413 (2025-04-13)

jwcrypto: type most of the rest of `JWT` and `JWKSet.generate` function ([#13807](https://github.com/python/typeshed/pull/13807))

## 1.5.0.20250326 (2025-03-26)

Improve `jwcrypto` ([#13715](https://github.com/python/typeshed/pull/13715))

## 1.5.0.20241221 (2024-12-21)

Update to mypy 1.14 ([#13272](https://github.com/python/typeshed/pull/13272))

## 1.5.0.20240925 (2024-09-25)

Add basic jwcrypto stubs ([#12687](https://github.com/python/typeshed/pull/12687))

