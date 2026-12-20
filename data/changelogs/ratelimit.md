## [2.2.0.20261220](https://pypi.org/project/types-ratelimit/2.2.0.20261220/) (2026-12-20)

* Account for None when raise_on_limit is false ([#17201](https://github.com/python/typeshed/pull/17201))

    The wrapper returns without calling the function when the quota is exhausted and exceptions are disabled. Preserve the original result when the default is used, and include None if the flag may be false.

    Co-authored-by: vamshi <231398015+vamshi10296@users.noreply.github.com>

## [2.2.0.20261202](https://pypi.org/project/types-ratelimit/2.2.0.20261202/) (2026-12-02)

* Replace FloatInt with float | int ([#16950](https://github.com/python/typeshed/pull/16950))

## [2.2.0.20261122](https://pypi.org/project/types-ratelimit/2.2.0.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## 2.2.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 2.2.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 2.2.0.20250501 (2025-05-01)

Add ratelimit stubs ([#13909](https://github.com/python/typeshed/pull/13909))

