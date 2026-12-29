## [0.23.2.20261229](https://pypi.org/project/types-docutils/0.23.2.20261229/) (2026-12-29)

* Update outdated `Any trick` documentation link ([#17517](https://github.com/python/typeshed/pull/17517))

* Fix return type of LaTeXTranslator.pop_output_collector ([#17495](https://github.com/python/typeshed/pull/17495))

* Replace FloatInt with float | int ([#17474](https://github.com/python/typeshed/pull/17474))

* Replace `FloatInt` with `float` ([#17548](https://github.com/python/typeshed/pull/17548))

## [0.23.2.20261219](https://pypi.org/project/types-docutils/0.23.2.20261219/) (2026-12-19)

* Bump docutils to 0.23.2 ([#17230](https://github.com/python/typeshed/pull/17230))

    Release: https://pypi.org/pypi/docutils/0.23.2 \
    Homepage: https://docutils.sourceforge.io \
    Repository: https://sourceforge.net/p/docutils/code \
    Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/docutils \
    Changelog: https://docutils.sourceforge.io/HISTORY.html

    If stubtest fails for this PR:
    - Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
    - Fix stubtest failures in another PR, then close this PR

    Co-authored-by: stubsabot <>

## [0.23.1.20261215](https://pypi.org/project/types-docutils/0.23.1.20261215/) (2026-12-15)

* Reporter.debug() can return None ([#16882](https://github.com/python/typeshed/pull/16882))

    Reporter.debug() returns the system message only when debug_flag is
    set, and None otherwise.

## [0.23.1.20261212](https://pypi.org/project/types-docutils/0.23.1.20261212/) (2026-12-12)

* Bump docutils to 0.23.1 ([#16941](https://github.com/python/typeshed/pull/16941))

    Release: https://pypi.org/pypi/docutils/0.23.1 \
    Homepage: https://docutils.sourceforge.io \
    Repository: https://sourceforge.net/p/docutils/code \
    Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/docutils \
    Changelog: https://docutils.sourceforge.io/HISTORY.html

    If stubtest fails for this PR:
    - Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
    - Fix stubtest failures in another PR, then close this PR

    Co-authored-by: stubsabot <>

## [0.23.0.20261122](https://pypi.org/project/types-docutils/0.23.0.20261122/) (2026-11-22)

* Replace final `FloatInt` instances ([#16887](https://github.com/python/typeshed/pull/16887))

    - `unittest.mock.ThreadingMixin.DEFAULT_TIMEOUT` was marked as final
    by accident.
    - `jenkins.DEFAULT_TIMEOUT` is a sentinel, not `float`.
    - Reportlab landscape and portrait only accept float arguments if they return only float values.

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [0.23.0.20261107](https://pypi.org/project/types-docutils/0.23.0.20261107/) (2026-11-07)

* Fix typos in stub comments ([#16715](https://github.com/python/typeshed/pull/16715))

    Co-authored-by: Claude Opus 5 <noreply@anthropic.com>

## [0.23.0.20261030](https://pypi.org/project/types-docutils/0.23.0.20261030/) (2026-10-30)

* Mark the Any trick with `MaybeNone` in third-party stubs ([#16627](https://github.com/python/typeshed/pull/16627))

    - No change for type checkers, `MaybeNone` is an alias for `Any`
    - `regex`: match groups and `split()` results, matching stdlib `re`
    - `shapely`: indexed getters, `STRtree.nearest()` and `boundary`
    - `PyYAML`, `requests`, `pyserial`, `docutils`: attributes that can be `None`
    - `yt-dlp`: `read_stdin()`, matching `sys.stdin`

    Closes #12822
    Refs #12855

## [0.23.0.20260923](https://pypi.org/project/types-docutils/0.23.0.20260923/) (2026-09-23)

* Annotate publish_doctree parameters ([#16416](https://github.com/python/typeshed/pull/16416))

## [0.23.0.20260917](https://pypi.org/project/types-docutils/0.23.0.20260917/) (2026-09-17)

* Annotate publish_doctree return type ([#16399](https://github.com/python/typeshed/pull/16399))

## [0.23.0.20260911](https://pypi.org/project/types-docutils/0.23.0.20260911/) (2026-09-11)

* Improve types in `docutils.io` ([#16260](https://github.com/python/typeshed/pull/16260))

## [0.23.0.20260827](https://pypi.org/project/types-docutils/0.23.0.20260827/) (2026-08-27)

* Bump to 0.23 ([#16257](https://github.com/python/typeshed/pull/16257))

* Type `Publisher` attributes and the source/destination classes in `docutils.core` ([#16268](https://github.com/python/typeshed/pull/16268))

## [0.22.3.20260724](https://pypi.org/project/types-docutils/0.22.3.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 0.22.3.20260712 (2026-07-12)

Avoid class-scope name collisions in stubs ([#15994](https://github.com/python/typeshed/pull/15994))

Class members such as list, type, cursor, Model, and datetime shadow the builtins, classes, or modules referenced by nearby annotations. ty then resolves those annotations to Unknown, which can hide invalid calls in APIs including docker, sqlite3, psycopg2, Markdown, and requests.

Qualify shadowed builtins and use private aliases for colliding imports and classes. This removes 15 stdlib and 120 third-party collision diagnostics under ty 0.0.58, restores the affected public types, and fixes four existing psycopg2 type assertions.

## 0.22.3.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 0.22.3.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 0.22.3.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 0.22.3.20260322 (2026-03-22)

Add `@type_check_only` to stub-only private classes in various third-party stubs ([#15535](https://github.com/python/typeshed/pull/15535))

## 0.22.3.20260316 (2026-03-16)

Fix `Final` literal values in various third-party stubs ([#15521](https://github.com/python/typeshed/pull/15521))

## 0.22.3.20260223 (2026-02-23)

Add missing __slots__ to third-party packages ([#15454](https://github.com/python/typeshed/pull/15454))

## 0.22.3.20251115 (2025-11-15)

[docutils] Update to 0.22.3 ([#14993](https://github.com/python/typeshed/pull/14993))

## 0.22.2.20251006 (2025-10-06)

docutils: docutils.nodes.Node.next_node can return `None` ([#14833](https://github.com/python/typeshed/pull/14833))

## 0.22.2.20250924 (2025-09-24)

[stubsabot] Bump docutils to 0.22.2 ([#14765](https://github.com/python/typeshed/pull/14765))

## 0.22.1.20250923 (2025-09-23)

[docutils] Update to 0.22.1 ([#14737](https://github.com/python/typeshed/pull/14737))

## 0.22.0.20250919 (2025-09-19)

[docutils] Extend applicable types to _ContentModelCategory ([#14719](https://github.com/python/typeshed/pull/14719))

## 0.22.0.20250914 (2025-09-14)

Update mypy to 1.18.1 ([#14699](https://github.com/python/typeshed/pull/14699))

## 0.22.0.20250822 (2025-08-22)

Add __slots__ to third-party packages using stubdefaulter ([#14619](https://github.com/python/typeshed/pull/14619))

Add missing defaults to third-party stubs ([#14617](https://github.com/python/typeshed/pull/14617))

## 0.22.0.20250814 (2025-08-14)

[docutils] Bump to 0.22.* ([#14500](https://github.com/python/typeshed/pull/14500))

## 0.21.0.20250809 (2025-08-09)

[docutils] Add return types for a few docutils table methods ([#14493](https://github.com/python/typeshed/pull/14493))

Mark stub-only private symbols as `@type_check_only` in third-party stubs ([#14545](https://github.com/python/typeshed/pull/14545))

## 0.21.0.20250728 (2025-07-28)

[docutils] Add missing stubs ([#14438](https://github.com/python/typeshed/pull/14438))

Type inline_text in stubs/docutils/docutils/parsers/rst/states.pyi ([#14467](https://github.com/python/typeshed/pull/14467))

## 0.21.0.20250727 (2025-07-27)

[docutils] Fix type of standalone.Reader.document ([#14447](https://github.com/python/typeshed/pull/14447))

## 0.21.0.20250722 (2025-07-22)

[docutils] Add missing stubs for `writers` dir ([#14223](https://github.com/python/typeshed/pull/14223))

## 0.21.0.20250715 (2025-07-15)

[docutils] Add missing stubs for `transforms` dir ([#14234](https://github.com/python/typeshed/pull/14234))

## 0.21.0.20250710 (2025-07-10)

[docutils] Fix issue with `*_path` params ([#14383](https://github.com/python/typeshed/pull/14383))

## 0.21.0.20250708 (2025-07-08)

[docutils] Add missing stubs for `readers` dir ([#14242](https://github.com/python/typeshed/pull/14242))

[docutils] Impove main stubs ([#14107](https://github.com/python/typeshed/pull/14107))

[docutils] Add `parsers.commonmark_wrapper` ([#14243](https://github.com/python/typeshed/pull/14243))

## 0.21.0.20250604 (2025-06-04)

Improve `docutils.parsers` ([#14191](https://github.com/python/typeshed/pull/14191))

## 0.21.0.20250526 (2025-05-26)

Bump flake8-pyi to 25.5.0 ([#14140](https://github.com/python/typeshed/pull/14140))

## 0.21.0.20250525 (2025-05-25)

Improve `docutils` LanguageImporter's ([#14130](https://github.com/python/typeshed/pull/14130))

## 0.21.0.20250523 (2025-05-23)

Add `visit_*` and `depart_*` methods to `docutils` visitor classes ([#13928](https://github.com/python/typeshed/pull/13928))

Improve languages dirs for `docutils` ([#14124](https://github.com/python/typeshed/pull/14124))

Improve `docutils.utils` ([#14122](https://github.com/python/typeshed/pull/14122))

Expand docutils.core.Publisher.get_settings types ([#14112](https://github.com/python/typeshed/pull/14112))

## 0.21.0.20250516 (2025-05-16)

Replace `Incomplete | None = None` in third party stubs ([#14063](https://github.com/python/typeshed/pull/14063))

## 0.21.0.20250514 (2025-05-14)

Replace incomplete module markers ([#14030](https://github.com/python/typeshed/pull/14030))

## 0.21.0.20241128 (2024-11-28)

Generate `docutils.core` and type `publish_parts`'s return type ([#13118](https://github.com/python/typeshed/pull/13118))

## 0.21.0.20241005 (2024-10-05)

improve type annotations in 'docutils.frontend' ([#12735](https://github.com/python/typeshed/pull/12735))

Co-authored-by: daniel.eades <daniel.eades@seebyte.com>

## 0.21.0.20241004 (2024-10-04)

add type annotations for 'docutils.parsers.rst.directives.admonitions' ([#12396](https://github.com/python/typeshed/pull/12396))

add type annotations to docutils.writers ([#12420](https://github.com/python/typeshed/pull/12420))

Co-authored-by: daniel.eades <daniel.eades@seebyte.com>
Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>
Co-authored-by: James Addison <55152140+jayaddison@users.noreply.github.com>

## 0.21.0.20240907 (2024-09-07)

Fix type of `transform` argument of `docutils.nodes.pending.__init__` ([#12459](https://github.com/python/typeshed/pull/12459))

add type stubs for 'docutils.parsers.rst.directives.references' ([#12442](https://github.com/python/typeshed/pull/12442))

## 0.21.0.20240724 (2024-07-24)

Add type annotations for 'docutils.writers.latex2e.Babel' ([#12394](https://github.com/python/typeshed/pull/12394))

Add docutils.utils.roman ([#12393](https://github.com/python/typeshed/pull/12393))

## 0.21.0.20240711 (2024-07-11)

Docutils: wrong type: SystemMessage vs system_message ([#12314](https://github.com/python/typeshed/pull/12314))

## 0.21.0.20240710 (2024-07-10)

improve type annotations in 'docutils.parsers.rst.states' ([#11545](https://github.com/python/typeshed/pull/11545))

## 0.21.0.20240708 (2024-07-08)

remove generic 'context' from 'docutils.parsers.rst.RSTState' ([#12291](https://github.com/python/typeshed/pull/12291))

## 0.21.0.20240704 (2024-07-04)

Expand docutils.parsters.rst.states ([#12226](https://github.com/python/typeshed/pull/12226))

## 0.21.0.20240423 (2024-04-23)

Bump docutils to 0.21.* ([#11805](https://github.com/python/typeshed/pull/11805))

## 0.20.0.20240406 (2024-04-06)

docutils: Correct 'parsers.rst.directives.format_values' ([#11719](https://github.com/python/typeshed/pull/11719))

## 0.20.0.20240331 (2024-03-31)

Remove bare Incomplete annotations in third-party stubs ([#11671](https://github.com/python/typeshed/pull/11671))

Add annotations to docutils.parsers.rst.directives.parts ([#11667](https://github.com/python/typeshed/pull/11667))

## 0.20.0.20240317 (2024-03-17)

improve type annotations in 'docutils.nodes.Element' ([#11539](https://github.com/python/typeshed/pull/11539))

## 0.20.0.20240316 (2024-03-16)

improve type annotations in 'docutils.utils.Reporter' ([#11521](https://github.com/python/typeshed/pull/11521))

## 0.20.0.20240315 (2024-03-15)

improve type annotations in 'docutils.parsers.rst.directives' ([#11597](https://github.com/python/typeshed/pull/11597))

## 0.20.0.20240314 (2024-03-14)

improve type annotations in 'docutils.statemachine' ([#11469](https://github.com/python/typeshed/pull/11469))

improve type annotations in 'docutils.parsers.rst.directives.misc' ([#11524](https://github.com/python/typeshed/pull/11524))

Co-authored-by: daniel.eades <daniel.eades@seebyte.com>
Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

## 0.20.0.20240311 (2024-03-11)

Use PEP 570 syntax in third party stubs ([#11554](https://github.com/python/typeshed/pull/11554))

## 0.20.0.20240310 (2024-03-10)

`docutils`: Use `ClassVar` for `Directive` class variables ([#11550](https://github.com/python/typeshed/pull/11550))

These are intended to be set as class variables, in subclasses of Directive, rather
than instance variables.

See also:
- https://docutils.sourceforge.io/docs/howto/rst-directives.html#the-directive-class
- https://docutils.sourceforge.io/docs/howto/rst-directives.html#admonitions

improve type annotations in 'docutils.io.Input' ([#11540](https://github.com/python/typeshed/pull/11540))

## 0.20.0.20240309 (2024-03-09)

improve type annotations in 'docutils.utils' ([#11526](https://github.com/python/typeshed/pull/11526))

Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

Improve type annotations in 'docutils.parsers.rst' ([#11523](https://github.com/python/typeshed/pull/11523))

## 0.20.0.20240308 (2024-03-08)

improve type annotations in 'docutils.parsers.rst.tableparser' ([#11530](https://github.com/python/typeshed/pull/11530))

Co-authored-by: daniel.eades <daniel.eades@seebyte.com>

## 0.20.0.20240304 (2024-03-04)

improve type annotations in 'docutils.parsers.rst.states.Inliner' ([#11473](https://github.com/python/typeshed/pull/11473))

## 0.20.0.20240303 (2024-03-03)

improve type annotations in 'docutils.readers.doctree' ([#11492](https://github.com/python/typeshed/pull/11492))

improve type annotations in 'docutils.parsers.rst.roles' ([#11481](https://github.com/python/typeshed/pull/11481))

Co-authored-by: daniel.eades <daniel.eades@seebyte.com>

## 0.20.0.20240302 (2024-03-02)

improve type annotations in 'docutils.readers' ([#11490](https://github.com/python/typeshed/pull/11490))

Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

## 0.20.0.20240227 (2024-02-27)

Improve type annotations in 'docutils.node.document' ([#11468](https://github.com/python/typeshed/pull/11468))

## 0.20.0.20240201 (2024-02-01)

[docutils] Add remaining node classes and functions ([#11255](https://github.com/python/typeshed/pull/11255))

Co-authored-by: Sebastian Rittau <srittau@rittau.biz>
Co-authored-by: Avasam <samuel.06@hotmail.com>

## 0.20.0.20240126 (2024-01-26)

Add docutils.nodes.system_message and .BackLinkable

Add stubs for docutils.nodes.system_message and docutils.nodes.BackLinkable

Ad docutils.nodes.raw and docutils.nodes.Inline ([#11312](https://github.com/python/typeshed/pull/11312))

## 0.20.0.20240125 (2024-01-25)

Add type stubs for docutils.nodes.literal_block and docutils.nodes.Fi… ([#11308](https://github.com/python/typeshed/pull/11308))

Add substitution_defs to docutils.nodes.document ([#11307](https://github.com/python/typeshed/pull/11307))

## 0.20.0.20240106 (2024-01-06)

Update typing_extensions imports in third-party stubs ([#11245](https://github.com/python/typeshed/pull/11245))

## 0.20.0.3 (2023-08-16)

Docutils frontend fix ([#10569](https://github.com/python/typeshed/pull/10569))

## 0.20.0.2 (2023-08-13)

Fill in all missing `upstream_repository` fields ([#10571](https://github.com/python/typeshed/pull/10571))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 0.20.0.1 (2023-05-10)

Add `partial_stub` metadata field ([#10157](https://github.com/python/typeshed/pull/10157))

## 0.20.0.0 (2023-05-10)

Bump docutils to 0.20.* ([#10167](https://github.com/python/typeshed/pull/10167))

## 0.19.1.9 (2023-05-03)

[docutils] Add items to docutils.node ([#10102](https://github.com/python/typeshed/pull/10102))

* Add class paragraph
* Add class TextElement
* Add Element.index(), .remove(), and .insert()

## 0.19.1.8 (2023-04-29)

docutils: Input can take bytearray ([#10108](https://github.com/python/typeshed/pull/10108))

Part of #9006

docutils: add nodes.General; make Element iterable ([#10099](https://github.com/python/typeshed/pull/10099))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 0.19.1.7 (2023-03-27)

Add defaults for third-party stubs A-D ([#9952](https://github.com/python/typeshed/pull/9952))

## 0.19.1.6 (2023-02-22)

Update `Unused` parameters in `stubs/` ([#9704](https://github.com/python/typeshed/pull/9704))

* Update _Unused TypeAlias

* Update `object | None` params

* Replace unused `object` parameters with `Unused` alias

## 0.19.1.5 (2023-02-21)

Stubtest settings: change `ignore_missing_stub` default to `false` ([#9779](https://github.com/python/typeshed/pull/9779))

If you're reading about this commit from an autogenerated changelog entry, this should have no user-visible impact on how the stubs are interpreted by a type checker; it's just an internal change to how typeshed's tests work.

## 0.19.1.4 (2023-02-15)

Use `typing_extensions.Self` instead of `_typeshed.Self` ([#9702](https://github.com/python/typeshed/pull/9702))

## 0.19.1.3 (2023-02-06)

Use `OSError` instead of `IOError` ([#9683](https://github.com/python/typeshed/pull/9683))

## 0.19.1.2 (2023-01-18)

Replace `Any` with `Incomplete` in many places ([#9558](https://github.com/python/typeshed/pull/9558))

## 0.19.1.1 (2022-10-15)

Use `Incomplete` instead of `Any` in `__getattr__` ([#8903](https://github.com/python/typeshed/pull/8903))

## 0.19.1 (2022-09-11)

Add missing attributes for docutils.io ([#8716](https://github.com/python/typeshed/pull/8716))

Co-authored-by: Alex Waygood <Alex.Waygood@Gmail.com>

## 0.19.0 (2022-07-08)

[stubsabot] Bump docutils to 0.19.* ([#8260](https://github.com/python/typeshed/pull/8260))

## 0.18.3 (2022-04-20)

Use `TypeAlias` for type aliases where possible, part II ([#7667](https://github.com/python/typeshed/pull/7667))

## 0.18.2 (2022-04-16)

Third-party stubs: import from `collections.abc` where possible ([#7637](https://github.com/python/typeshed/pull/7637))

## 0.18.1 (2022-04-16)

Use `TypeAlias` where possible for type aliases ([#7630](https://github.com/python/typeshed/pull/7630))

## 0.18.0 (2022-02-28)

docutils: complete nodes.Node & bump version to 0.18.* ([#7380](https://github.com/python/typeshed/pull/7380))

## 0.17.7 (2022-02-24)

docutils: Add missing dunders to nodes.Element ([#7377](https://github.com/python/typeshed/pull/7377))

## 0.17.6 (2022-02-21)

Improve docutils stubs ([#7256](https://github.com/python/typeshed/pull/7256))

## 0.17.5 (2022-02-03)

Use `_typeshed.Self` in `docutils.VersionInfo` and `os.sched_param` ([#7117](https://github.com/python/typeshed/pull/7117))

## 0.17.4 (2022-01-08)

Use lowercase `type` everywhere ([#6853](https://github.com/python/typeshed/pull/6853))

## 0.17.2 (2021-12-28)

Use PEP 585 syntax wherever possible ([#6717](https://github.com/python/typeshed/pull/6717))

## 0.17.1 (2021-10-12)

Add star to all non-0.1 versions ([#6146](https://github.com/python/typeshed/pull/6146))

