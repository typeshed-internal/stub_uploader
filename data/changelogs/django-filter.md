## [26.2.0.20261229](https://pypi.org/project/types-django-filter/26.2.0.20261229/) (2026-12-29)

* Fix return types of the model field helpers ([#17391](https://github.com/python/typeshed/pull/17391))

## [26.2.0.20261227](https://pypi.org/project/types-django-filter/26.2.0.20261227/) (2026-12-27)

* Enforce new flake8-pyi rules for `Final` ([#17504](https://github.com/python/typeshed/pull/17504))

## [26.2.0.20261220](https://pypi.org/project/types-django-filter/26.2.0.20261220/) (2026-12-20)

* add support for callable queryset getter ([#16453](https://github.com/python/typeshed/pull/16453))

* Mark to_html, BaseCSVWidget.value_from_datadict and filter_for_lookup as possibly None ([#16877](https://github.com/python/typeshed/pull/16877))

* Correct translate_validation types ([#17222](https://github.com/python/typeshed/pull/17222))

    Accept Django ErrorDict and return DRF ValidationError. Type FilterSet.errors as ErrorDict so callers can pass it directly, and declare the optional DRF stubs dependency.

## [26.2.0.20261107](https://pypi.org/project/types-django-filter/26.2.0.20261107/) (2026-11-07)

* Mark always-set FilterSet and OrderingFilter attributes non-optional ([#16712](https://github.com/python/typeshed/pull/16712))

## [26.2.0.20261005](https://pypi.org/project/types-django-filter/26.2.0.20261005/) (2026-10-05)

* Bump django-filter to 26.2.* ([#16472](https://github.com/python/typeshed/pull/16472))

    Release: https://pypi.org/pypi/django-filter/26.2 \
    Homepage: https://github.com/carltongibson/django-filter/tree/main \
    Repository: https://github.com/carltongibson/django-filter/ \
    Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/django-filter \
    Changelog: https://github.com/carltongibson/django-filter/blob/main/CHANGES.rst \
    Diff: https://github.com/carltongibson/django-filter/compare/26.1...26.2

    Stubsabot analysis of the diff between the two releases:
     - 0 public Python files have been added.
     - 0 files included in typeshed's stubs have been deleted.
     - 2 files included in typeshed's stubs have been modified or renamed: `django_filters/__init__.py`, `django_filters/widgets.py`.
     - Total lines of Python code added: 19.
     - Total lines of Python code deleted: 2.

    If stubtest fails for this PR:
    - Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
    - Fix stubtest failures in another PR, then close this PR

    Co-authored-by: stubsabot <>

## [26.1.0.20260906](https://pypi.org/project/types-django-filter/26.1.0.20260906/) (2026-09-06)

* Broaden OrderingFilter fields parameter ([#16246](https://github.com/python/typeshed/pull/16246))

## [26.1.0.20260807](https://pypi.org/project/types-django-filter/26.1.0.20260807/) (2026-08-07)

* Update for django-stubs 6.0.8 ([#16152](https://github.com/python/typeshed/pull/16152))

## 26.1.0.20260713 (2026-07-13)

[django-filter] Bump to 26.1.* ([#16008](https://github.com/python/typeshed/pull/16008))

## 25.2.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 25.2.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 25.2.0.20260402 (2026-04-02)

Rename `requires` to `dependencies` in METADATA files ([#15594](https://github.com/python/typeshed/pull/15594))

## 25.2.0.20260213 (2026-02-13)

[django-filter] fix return type for MultipleChoiceFilter.get_filter_predicate ([#15418](https://github.com/python/typeshed/pull/15418))

## 25.2.0.20251228 (2025-12-28)

[django-filter] Fix BaseFilterSet.filter_for_lookup return type ([#15171](https://github.com/python/typeshed/pull/15171))

## 25.2.0.20251010 (2025-10-10)

[django-filter] Broaden OrderingFilter fields parameter type ([#14856](https://github.com/python/typeshed/pull/14856))

## 25.2.0.20251007 (2025-10-07)

[stubsabot] Bump django-filter to 25.2.* ([#14836](https://github.com/python/typeshed/pull/14836))

## 25.1.0.20250923 (2025-09-23)

[django-filter] Improve stubtest comment ([#14738](https://github.com/python/typeshed/pull/14738))

## 25.1.0.20250914 (2025-09-14)

Update mypy to 1.18.1 ([#14699](https://github.com/python/typeshed/pull/14699))

## 25.1.0.20250815 (2025-08-15)

[django-filter] Improve constructor param types and add missing re-exports ([#14556](https://github.com/python/typeshed/pull/14556))

* Accept `StrOrPromise` for field labels -- allow Django lazy translated strings.
* Added `__init__` params that are inherited from parent classes. Reduced usage of loosely typed `*args, **kwargs`.
* Removed `__init__` method type hints from classes whose parameters are same as parent class -- to avoid duplicating them.
* Added missing re-exports to `django_filters/rest_framework/__init__.pyi` -- the imports in this file are clearly meant as re-export

[django-filter] Replace list with more generic Sequence ([#14567](https://github.com/python/typeshed/pull/14567))

## 25.1.0.20250809 (2025-08-09)

[django-filter] Add type stubs ([#14540](https://github.com/python/typeshed/pull/14540))

