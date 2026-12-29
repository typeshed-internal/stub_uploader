## [0.28.0.20261229](https://pypi.org/project/types-pyxdg/0.28.0.20261229/) (2026-12-29)

* Fix icon theme parameters and optional MIME results ([#17362](https://github.com/python/typeshed/pull/17362))

## [0.28.0.20261223](https://pypi.org/project/types-pyxdg/0.28.0.20261223/) (2026-12-23)

* Replace FloatInt with float ([#17333](https://github.com/python/typeshed/pull/17333))

## [0.28.0.20261215](https://pypi.org/project/types-pyxdg/0.28.0.20261215/) (2026-12-15)

* Menu and icon lookups can return None ([#16881](https://github.com/python/typeshed/pull/16881))

    Menu.getMenu(), Menu.getMenuEntry(), getIconPath() and getIconData()
    return None when nothing matches. getMenuEntry() compares its argument
    with MenuEntry.DesktopFileID, so the parameter is str, not int.

## [0.28.0.20261122](https://pypi.org/project/types-pyxdg/0.28.0.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [0.28.0.20261106](https://pypi.org/project/types-pyxdg/0.28.0.20261106/) (2026-11-06)

* Allow None return from load_first_config ([#16705](https://github.com/python/typeshed/pull/16705))

## [0.28.0.20261017](https://pypi.org/project/types-pyxdg/0.28.0.20261017/) (2026-10-17)

* Replace deprecated `typing.List` and friends ([#16527](https://github.com/python/typeshed/pull/16527))

## [0.28.0.20261008](https://pypi.org/project/types-pyxdg/0.28.0.20261008/) (2026-10-08)

* Enable Ruff `preview` and use human-readable rule names ([#16496](https://github.com/python/typeshed/pull/16496))

## 0.28.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 0.28.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 0.28.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 0.28.0.20251115 (2025-11-15)

[pyxdg] Annotate Incompletes and fix getFiles return annotation ([#15028](https://github.com/python/typeshed/pull/15028))

## 0.28.0.20250622 (2025-06-22)

[pyxdg] Remove from pyrightconfig ([#14309](https://github.com/python/typeshed/pull/14309))

## 0.28.0.20240106 (2024-01-06)

Update typing_extensions imports in third-party stubs ([#11245](https://github.com/python/typeshed/pull/11245))

## 0.28.0.1 (2023-11-09)

Bump flake8-pyi to 23.11.0 ([#10997](https://github.com/python/typeshed/pull/10997))

## 0.28.0.0 (2023-11-07)

Add pyxdg stubs ([#10163](https://github.com/python/typeshed/pull/10163))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

