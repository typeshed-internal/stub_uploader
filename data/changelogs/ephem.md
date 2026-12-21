## [4.2.0.20261221](https://pypi.org/project/types-ephem/4.2.0.20261221/) (2026-12-21)

* Update stubs for mypy 2.5.0 ([#17256](https://github.com/python/typeshed/pull/17256))

## [4.2.0.20261122](https://pypi.org/project/types-ephem/4.2.0.20261122/) (2026-11-22)

* Replace final `FloatInt` instances ([#16887](https://github.com/python/typeshed/pull/16887))

    - `unittest.mock.ThreadingMixin.DEFAULT_TIMEOUT` was marked as final
    by accident.
    - `jenkins.DEFAULT_TIMEOUT` is a sentinel, not `float`.
    - Reportlab landscape and portrait only accept float arguments if they return only float values.

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [4.2.0.20260724](https://pypi.org/project/types-ephem/4.2.0.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 4.2.0.20260712 (2026-07-12)

Avoid class-scope name collisions in stubs ([#15994](https://github.com/python/typeshed/pull/15994))

Class members such as list, type, cursor, Model, and datetime shadow the builtins, classes, or modules referenced by nearby annotations. ty then resolves those annotations to Unknown, which can hide invalid calls in APIs including docker, sqlite3, psycopg2, Markdown, and requests.

Qualify shadowed builtins and use private aliases for colliding imports and classes. This removes 15 stdlib and 120 third-party collision diagnostics under ty 0.0.58, restores the affected public types, and fixes four existing psycopg2 type assertions.

## 4.2.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 4.2.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 4.2.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 4.2.0.20260402 (2026-04-02)

[ephem] Remove wrong protocol base classes ([#15587](https://github.com/python/typeshed/pull/15587))

## 4.2.0.20260116 (2026-01-16)

Add stubs for ephem ([#15191](https://github.com/python/typeshed/pull/15191))

