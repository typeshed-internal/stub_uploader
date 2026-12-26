## [27.0.1.20261226](https://pypi.org/project/types-gunicorn/27.0.1.20261226/) (2026-12-26)

* Fix return type of timeout_ctx ([#17482](https://github.com/python/typeshed/pull/17482))

## [27.0.1.20261224](https://pypi.org/project/types-gunicorn/27.0.1.20261224/) (2026-12-24)

* Correct return types that do not match the implementation ([#17351](https://github.com/python/typeshed/pull/17351))

## [27.0.1.20261220](https://pypi.org/project/types-gunicorn/27.0.1.20261220/) (2026-12-20)

* Type dirty app registries ([#17204](https://github.com/python/typeshed/pull/17204))

## [27.0.1.20261206](https://pypi.org/project/types-gunicorn/27.0.1.20261206/) (2026-12-06)

* Replace FloatInt with proper types ([#16986](https://github.com/python/typeshed/pull/16986))

## [27.0.1.20261122](https://pypi.org/project/types-gunicorn/27.0.1.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

* Update to 27.0.1 ([#16787](https://github.com/python/typeshed/pull/16787))

## [26.2.0.20261008](https://pypi.org/project/types-gunicorn/26.2.0.20261008/) (2026-10-08)

* Enable Ruff `preview` and use human-readable rule names ([#16496](https://github.com/python/typeshed/pull/16496))

## [26.2.0.20260827](https://pypi.org/project/types-gunicorn/26.2.0.20260827/) (2026-08-27)

* Update to 26.2.0 ([#16298](https://github.com/python/typeshed/pull/16298))

## [26.1.0.20260820](https://pypi.org/project/types-gunicorn/26.1.0.20260820/) (2026-08-20)

* Update to 26.1.0 ([#16242](https://github.com/python/typeshed/pull/16242))

## [26.0.0.20260807](https://pypi.org/project/types-gunicorn/26.0.0.20260807/) (2026-08-07)

* Run Pyrefly on typeshed stubs in CI ([#16155](https://github.com/python/typeshed/pull/16155))

## [26.0.0.20260728](https://pypi.org/project/types-gunicorn/26.0.0.20260728/) (2026-07-28)

* Use optional-dependencies for third-party packages ([#16089](https://github.com/python/typeshed/pull/16089))

## [26.0.0.20260725](https://pypi.org/project/types-gunicorn/26.0.0.20260725/) (2026-07-25)

* Use precise TypedDicts for ctl and dirty protocols ([#16087](https://github.com/python/typeshed/pull/16087))

* Use TypedDict for proxy_protocol_info ([#16003](https://github.com/python/typeshed/pull/16003))

## [26.0.0.20260724](https://pypi.org/project/types-gunicorn/26.0.0.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 26.0.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 26.0.0.20260510 (2026-05-10)

[gunicorn] Fully remove eventlet support ([#15740](https://github.com/python/typeshed/pull/15740))

Looks like we already don't need this in the `stubtest-dependencies`
list anymore.
See: https://github.com/python/typeshed/pull/15723

## 26.0.0.20260509 (2026-05-09)

[gunicorn] Update to 26.0.0 ([#15723](https://github.com/python/typeshed/pull/15723))

Closes: #15702

## 25.3.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 25.3.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 25.3.0.20260402 (2026-04-02)

Rename `requires` to `dependencies` in METADATA files ([#15594](https://github.com/python/typeshed/pull/15594))

Update most test/lint dependencies ([#15582](https://github.com/python/typeshed/pull/15582))

## 25.3.0.20260331 (2026-03-31)

[gunicorn] Add precise return type for asgi.protocol:BodyReceiver.receive ([#15567](https://github.com/python/typeshed/pull/15567))

[gunicorn] Add precise return types for most of CommandHandlers methods ([#15568](https://github.com/python/typeshed/pull/15568))

## 25.3.0.20260328 (2026-03-28)

[gunicorn] Update to 25.3.0 ([#15563](https://github.com/python/typeshed/pull/15563))

## 25.2.0.20260326 (2026-03-26)

[gunicorn] Update to 25.2.0 ([#15555](https://github.com/python/typeshed/pull/15555))

## 25.1.0.20260215 (2026-02-15)

[gunicorn] Update to 25.1.0 ([#15425](https://github.com/python/typeshed/pull/15425))

## 25.0.3.20260211 (2026-02-11)

[stubsabot] Bump gunicorn to 25.0.3 ([#15408](https://github.com/python/typeshed/pull/15408))

## 25.0.2.20260210 (2026-02-10)

[gunicorn] Update to 25.0.2 ([#15385](https://github.com/python/typeshed/pull/15385))

## 25.0.0.20260204 (2026-02-04)

[gunicorn] Update to 25.0.* ([#15363](https://github.com/python/typeshed/pull/15363))

## 24.1.0.20260127 (2026-01-27)

[gunicorn] Revert * to patch version ([#15327](https://github.com/python/typeshed/pull/15327))

[gunicorn] Update to 24.1.0 ([#15323](https://github.com/python/typeshed/pull/15323))

## 23.0.0.20251031 (2025-10-31)

[gunicorn] Fix type of Arbiter.LISTENERS ([#14945](https://github.com/python/typeshed/pull/14945))

[gunicorn] Add `BaseSocket.sock` ([#14946](https://github.com/python/typeshed/pull/14946))

## 23.0.0.20251001 (2025-10-01)

Remove @override annotations ([#14806](https://github.com/python/typeshed/pull/14806))

## 23.0.0.20250923 (2025-09-23)

Add stubs for gunicorn ([#14690](https://github.com/python/typeshed/pull/14690))

