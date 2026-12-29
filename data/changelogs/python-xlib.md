## [0.33.0.20261229](https://pypi.org/project/types-python-xlib/0.33.0.20261229/) (2026-12-29)

* Replace `bytes` with `list[int]` in `query_keymap` ([#17507](https://github.com/python/typeshed/pull/17507))

## [0.33.0.20261206](https://pypi.org/project/types-python-xlib/0.33.0.20261206/) (2026-12-06)

* Replace FloatInt with float | int ([#17003](https://github.com/python/typeshed/pull/17003))

## [0.33.0.20261122](https://pypi.org/project/types-python-xlib/0.33.0.20261122/) (2026-11-22)

* Replace final `FloatInt` instances ([#16887](https://github.com/python/typeshed/pull/16887))

    - `unittest.mock.ThreadingMixin.DEFAULT_TIMEOUT` was marked as final
    by accident.
    - `jenkins.DEFAULT_TIMEOUT` is a sentinel, not `float`.
    - Reportlab landscape and portrait only accept float arguments if they return only float values.

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [0.33.0.20261101](https://pypi.org/project/types-python-xlib/0.33.0.20261101/) (2026-11-01)

* python-xlib: Fixes from Avasam/python-xlib#7 ([#16670](https://github.com/python/typeshed/pull/16670))

    Various fixes noticed by Claude Opus 5.5 whilst working on Avasam/python-xlib#7 that apply to `types-python-xlib`.

    - `rq.List` accepts `rq.Str`, a `ValueField` instance, or any parse-only type with a `parse_binary` method (like `Xlib.ext.xinput.ClassInfo`) as its type. `rq.FixedList` accepts the same types
    - Value fields accept `None` as their name. `rq.Field.name` is `str | None` to match the runtime class default, so the `*.name` stubtest allowlist entry is no longer needed
    - `rq.Object` accepts a tuple, dict or `DictWrapper` as its default, and `rq.Object.default` has the same type
    - `rq.Str.pack_value` accepts `bytes`
    - `rq.Struct.fields` is a variable-length tuple, not single

## [0.33.0.20261006](https://pypi.org/project/types-python-xlib/0.33.0.20261006/) (2026-10-06)

* Update pyrefly to 1.3.1 ([#16469](https://github.com/python/typeshed/pull/16469))

## [0.33.0.20260724](https://pypi.org/project/types-python-xlib/0.33.0.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 0.33.0.20260712 (2026-07-12)

Avoid class-scope name collisions in stubs ([#15994](https://github.com/python/typeshed/pull/15994))

Class members such as list, type, cursor, Model, and datetime shadow the builtins, classes, or modules referenced by nearby annotations. ty then resolves those annotations to Unknown, which can hide invalid calls in APIs including docker, sqlite3, psycopg2, Markdown, and requests.

Qualify shadowed builtins and use private aliases for colliding imports and classes. This removes 15 stdlib and 120 third-party collision diagnostics under ty 0.0.58, restores the affected public types, and fixes four existing psycopg2 type assertions.

## 0.33.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 0.33.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 0.33.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 0.33.0.20250809 (2025-08-09)

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 0.33.0.20250602 (2025-06-02)

Update mypy to 1.16.0 ([#14194](https://github.com/python/typeshed/pull/14194))

Co-authored-by: Sebastian Rittau <srittau@rittau.biz>
Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 0.33.0.20250528 (2025-05-28)

Remove old compatibility alias `_BufferWithLen` ([#14151](https://github.com/python/typeshed/pull/14151))

## 0.33.0.20240407 (2024-04-07)

[python-xlib] Use a protocol for PIL.Image.Image argument ([#11722](https://github.com/python/typeshed/pull/11722))

## 0.33.0.20240406 (2024-04-06)

Depend on Pillow instead of types-Pillow ([#11720](https://github.com/python/typeshed/pull/11720))

## 0.33.0.20240402 (2024-04-02)

python-xlib: use `_typeshed.Unused` ([#11691](https://github.com/python/typeshed/pull/11691))

## 0.33.0.20240311 (2024-03-11)

Use PEP 570 syntax in third party stubs ([#11554](https://github.com/python/typeshed/pull/11554))

## 0.33.0.20240106 (2024-01-06)

Update typing_extensions imports in third-party stubs ([#11245](https://github.com/python/typeshed/pull/11245))

## 0.33.0.20231222 (2023-12-22)

Bump mypy (and a few other test dependencies) ([#11196](https://github.com/python/typeshed/pull/11196))

## 0.33.0.15 (2023-11-30)

Use `ConvertibleToInt`/`ConvertibleToFloat` in many third-party stubs ([#11022](https://github.com/python/typeshed/pull/11022))

Note: this may make the latest version of certain stubs packages incompatible with older versions of mypy and pyright.

## 0.33.0.14 (2023-11-09)

Bump flake8-pyi to 23.11.0 ([#10997](https://github.com/python/typeshed/pull/10997))

## 0.33.0.13 (2023-07-20)

Add an upstream_repository field to METADATA.toml ([#10487](https://github.com/python/typeshed/pull/10487))

Closes: #10478

## 0.33.0.12 (2023-04-13)

Style: prefer `type[Foo | Bar]` over `type[Foo] | type[Bar]` ([#10039](https://github.com/python/typeshed/pull/10039))

## 0.33.0.11 (2023-03-30)

`Xlib`: Use `bool` for parameters where the default is `False` ([#9990](https://github.com/python/typeshed/pull/9990))

## 0.33.0.10 (2023-03-27)

Add more default values to python-xlib ([#9960](https://github.com/python/typeshed/pull/9960))

## 0.33.0.9 (2023-03-22)

Add defaults for params and constants in python-xlib ([#9642](https://github.com/python/typeshed/pull/9642))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 0.33.0.8 (2023-02-24)

Fix some typos in comments ([#9802](https://github.com/python/typeshed/pull/9802))

## 0.33.0.7 (2023-02-21)

Stubtest settings: change `ignore_missing_stub` default to `false` ([#9779](https://github.com/python/typeshed/pull/9779))

If you're reading about this commit from an autogenerated changelog entry, this should have no user-visible impact on how the stubs are interpreted by a type checker; it's just an internal change to how typeshed's tests work.

## 0.33.0.6 (2023-02-09)

Use `_typeshed.FileDescriptorOrPath` in stubs ([#9695](https://github.com/python/typeshed/pull/9695))

## 0.33.0.5 (2023-02-07)

Enable flake8-pyi's Y037 ([#9686](https://github.com/python/typeshed/pull/9686))

## 0.33.0.4 (2023-02-07)

Bump mypy to 1.0 ([#9684](https://github.com/python/typeshed/pull/9684))

## 0.33.0.3 (2023-01-26)

python-xlib: remove workaround for pytype ([#9590](https://github.com/python/typeshed/pull/9590))

## 0.33.0.2 (2023-01-16)

`Xlib`: Import `Pattern` from `re`, not `typing` ([#9544](https://github.com/python/typeshed/pull/9544))

Refs https://github.com/PyCQA/flake8-pyi/pull/324

## 0.33.0.1 (2023-01-03)

Re-enable NQA102 ([#9426](https://github.com/python/typeshed/pull/9426))

re-enable NQA102

## 0.33.0.0 (2022-12-28)

Bump python-xlib to 0.33 ([#9420](https://github.com/python/typeshed/pull/9420))

## 0.32.0.1 (2022-12-07)

3rd-party stubtest: run on Python 3.10 ([#9342](https://github.com/python/typeshed/pull/9342))

## 0.32.0.0 (2022-11-30)

Added complete Xlib stubs ([#9279](https://github.com/python/typeshed/pull/9279))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

