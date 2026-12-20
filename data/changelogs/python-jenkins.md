## [1.8.3.20261220](https://pypi.org/project/types-python-jenkins/1.8.3.20261220/) (2026-12-20)

* Replace remaining Incomplete annotations ([#17081](https://github.com/python/typeshed/pull/17081))

## [1.8.3.20261122](https://pypi.org/project/types-python-jenkins/1.8.3.20261122/) (2026-11-22)

* Replace final `FloatInt` instances ([#16887](https://github.com/python/typeshed/pull/16887))

    - `unittest.mock.ThreadingMixin.DEFAULT_TIMEOUT` was marked as final
    by accident.
    - `jenkins.DEFAULT_TIMEOUT` is a sentinel, not `float`.
    - Reportlab landscape and portrait only accept float arguments if they return only float values.

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [1.8.3.20261117](https://pypi.org/project/types-python-jenkins/1.8.3.20261117/) (2026-11-17)

* Some methods can return None ([#16845](https://github.com/python/typeshed/pull/16845))

## 1.8.3.20260610 (2026-06-10)

Change dependencies from types-requests to requests ([#15813](https://github.com/python/typeshed/pull/15813))

## 1.8.3.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 1.8.3.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 1.8.3.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 1.8.3.20260402 (2026-04-02)

Rename `requires` to `dependencies` in METADATA files ([#15594](https://github.com/python/typeshed/pull/15594))

## 1.8.3.20251027 (2025-10-27)

[python-jenkins] Improve `get_jobs` and `get_all_jobs` return type ([#14547](https://github.com/python/typeshed/pull/14547))

## 1.8.3.20250805 (2025-08-05)

Bump python-jenkins to 1.8.3 ([#14520](https://github.com/python/typeshed/pull/14520))

Co-authored-by: Brian Schubert <brianm.schubert@gmail.com>

## 1.8.0.20240921 (2024-09-21)

Add stubs for python-jenkins ([#12582](https://github.com/python/typeshed/pull/12582))

Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

