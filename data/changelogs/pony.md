## [0.7.20.20261220](https://pypi.org/project/types-pony/0.7.20.20261220/) (2026-12-20)

* Annotate Database attributes and query statistics ([#17147](https://github.com/python/typeshed/pull/17147))

## [0.7.20.20261206](https://pypi.org/project/types-pony/0.7.20.20261206/) (2026-12-06)

* Replace FloatInt with proper types ([#17004](https://github.com/python/typeshed/pull/17004))

## [0.7.20.20261122](https://pypi.org/project/types-pony/0.7.20.20261122/) (2026-11-22)

* Replace final `FloatInt` instances ([#16887](https://github.com/python/typeshed/pull/16887))

    - `unittest.mock.ThreadingMixin.DEFAULT_TIMEOUT` was marked as final
    by accident.
    - `jenkins.DEFAULT_TIMEOUT` is a sentinel, not `float`.
    - Reportlab landscape and portrait only accept float arguments if they return only float values.

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [0.7.20.20260811](https://pypi.org/project/types-pony/0.7.20.20260811/) (2026-08-11)

* Update to 0.7.20 ([#16176](https://github.com/python/typeshed/pull/16176))

## [0.7.0.20260807](https://pypi.org/project/types-pony/0.7.0.20260807/) (2026-08-07)

* Run Pyrefly on typeshed stubs in CI ([#16155](https://github.com/python/typeshed/pull/16155))

## [0.7.0.20260728](https://pypi.org/project/types-pony/0.7.0.20260728/) (2026-07-28)

* Use optional-dependencies for third-party packages ([#16089](https://github.com/python/typeshed/pull/16089))

## [0.7.0.20260724](https://pypi.org/project/types-pony/0.7.0.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 0.7.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 0.7.0.20260508 (2026-05-08)

Drop 3.9 support for third-party packages ([#15707](https://github.com/python/typeshed/pull/15707))

Inline some unnecessary type aliases

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 0.7.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 0.7.0.20260402 (2026-04-02)

Rename `requires` to `dependencies` in METADATA files ([#15594](https://github.com/python/typeshed/pull/15594))

## 0.7.0.20260322 (2026-03-22)

Add `@type_check_only` to stub-only private classes in various third-party stubs ([#15535](https://github.com/python/typeshed/pull/15535))

## 0.7.0.20260223 (2026-02-23)

Add missing __slots__ to third-party packages ([#15454](https://github.com/python/typeshed/pull/15454))

## 0.7.0.20250822 (2025-08-22)

Add __slots__ to third-party packages using stubdefaulter ([#14619](https://github.com/python/typeshed/pull/14619))

## 0.7.0.20250717 (2025-07-17)

Add pony stubs ([#14361](https://github.com/python/typeshed/pull/14361))

