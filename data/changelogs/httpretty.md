## [1.1.4.20261215](https://pypi.org/project/types-httpretty/1.1.4.20261215/) (2026-12-15)

* match_https_hostname() and match_http_address() return URIMatcher | None ([#16880](https://github.com/python/typeshed/pull/16880))

    Both classmethods were annotated as returning bool, but in httpretty
    1.1.4 they iterate over `httpretty._entries` (whose keys are the
    URIMatcher instances created in register_uri()) and `return matcher`
    on a match, otherwise `return None`. Their docstrings also say they
    return a matcher or None, and httpretty's own callers check
    `if matcher is None`.

## [1.1.4.20261122](https://pypi.org/project/types-httpretty/1.1.4.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [1.1.4.20260827](https://pypi.org/project/types-httpretty/1.1.4.20260827/) (2026-08-27)

* Add stubs for httpretty ([#16048](https://github.com/python/typeshed/pull/16048))

