## [1.86.1.20261226](https://pypi.org/project/types-grpcio/1.86.1.20261226/) (2026-12-26)

* Replace FloatInt with float | int ([#17475](https://github.com/python/typeshed/pull/17475))

## [1.86.1.20261217](https://pypi.org/project/types-grpcio/1.86.1.20261217/) (2026-12-17)

* Bump grpcio to ~=1.86.1 ([#16926](https://github.com/python/typeshed/pull/16926))

    Co-authored-by: Jelle Zijlstra <jelle.zijlstra@gmail.com>

## [1.85.0.20261122](https://pypi.org/project/types-grpcio/1.85.0.20261122/) (2026-11-22)

* Replace float with FloatInt ([#16789](https://github.com/python/typeshed/pull/16789))

## [1.85.0.20261028](https://pypi.org/project/types-grpcio/1.85.0.20261028/) (2026-10-28)

* Bump grpcio to ~=1.85.0 ([#16621](https://github.com/python/typeshed/pull/16621))

    Release: https://pypi.org/pypi/grpcio/1.85.0 \
    Homepage: https://grpc.io \
    Repository: https://github.com/grpc/grpc \
    Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/grpcio \
    Diff: https://github.com/grpc/grpc/compare/v1.84.1...v1.85.0

    Stubsabot analysis of the diff between the two releases:
     - Total lines of Python code added: 168.
     - Total lines of Python code deleted: 61.

    If stubtest fails for this PR:
    - Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
    - Fix stubtest failures in another PR, then close this PR

    Co-authored-by: stubsabot <>

## [1.84.0.20261021](https://pypi.org/project/types-grpcio/1.84.0.20261021/) (2026-10-21)

* Replace more deprecated imports in tests ([#16573](https://github.com/python/typeshed/pull/16573))

## [1.84.0.20261020](https://pypi.org/project/types-grpcio/1.84.0.20261020/) (2026-10-20)

* Add `add_registered_method_handlers` to `Server` ([#16565](https://github.com/python/typeshed/pull/16565))

* Add `keys`, `values` and `items` to `aio.Metadata` ([#16566](https://github.com/python/typeshed/pull/16566))

## [1.84.0.20260928](https://pypi.org/project/types-grpcio/1.84.0.20260928/) (2026-09-28)

* Bump grpcio to ~=1.84.0 ([#16391](https://github.com/python/typeshed/pull/16391))

    Release: https://pypi.org/pypi/grpcio/1.84.0 \
    Homepage: https://grpc.io \
    Repository: https://github.com/grpc/grpc \
    Typeshed stubs: https://github.com/python/typeshed/tree/main/stubs/grpcio \
    Diff: https://github.com/grpc/grpc/compare/v1.83.1...v1.84.0

    Stubsabot analysis of the diff between the two releases:
     - Total lines of Python code added: 120.
     - Total lines of Python code deleted: 21.

    If stubtest fails for this PR:
    - Leave this PR open (as a reminder, and to prevent stubsabot from opening another PR)
    - Fix stubtest failures in another PR, then close this PR

## [1.83.0.20260730](https://pypi.org/project/types-grpcio/1.83.0.20260730/) (2026-07-30)

* Update to ~=1.83.0 ([#16110](https://github.com/python/typeshed/pull/16110))

## [1.82.1.20260724](https://pypi.org/project/types-grpcio/1.82.1.20260724/) (2026-07-24)

* Replace `NoReturn` with `Never` ([#16079](https://github.com/python/typeshed/pull/16079))

## 1.82.1.20260711 (2026-07-11)

[grpcio] Update to 1.82.1 ([#15986](https://github.com/python/typeshed/pull/15986))

## 1.0.0.20260614 (2026-06-14)

[grpcio] Fix AioRpcError.trailing_metadata and Metadata iteration ([#15899](https://github.com/python/typeshed/pull/15899))

## 1.0.0.20260607 (2026-06-07)

Add `grpc.experimental.gevent` stubs ([#15839](https://github.com/python/typeshed/pull/15839))

## 1.0.0.20260518 (2026-05-18)

Upgrade black to 26.5.0 ([#15801](https://github.com/python/typeshed/pull/15801))

## 1.0.0.20260514 (2026-05-14)

Allow None return from    grpc.aio.ServerInterceptor.intercept_service ([#15783](https://github.com/python/typeshed/pull/15783))

## 1.0.0.20260508 (2026-05-08)

Import some items from typing instead of typing_extensions ([#15711](https://github.com/python/typeshed/pull/15711))

Part of #13782

## 1.0.0.20260408 (2026-04-08)

Use dashes instead of underscores for METADATA.toml field names ([#15614](https://github.com/python/typeshed/pull/15614))

## 1.0.0.20251009 (2025-10-09)

grpcio: improve client interceptors ([#14831](https://github.com/python/typeshed/pull/14831))

## 1.0.0.20251001 (2025-10-01)

[grpcio] ServerInterceptor and GenericRpcHandler should not be generic ([#14785](https://github.com/python/typeshed/pull/14785))

## 1.0.0.20250914 (2025-09-14)

Update mypy to 1.18.1 ([#14699](https://github.com/python/typeshed/pull/14699))

## 1.0.0.20250703 (2025-07-03)

Make Mapping.get(default) more constrained ([#14360](https://github.com/python/typeshed/pull/14360))

## 1.0.0.20250603 (2025-06-03)

Improve grpcio serializer/deserializer types ([#14093](https://github.com/python/typeshed/pull/14093))

## 1.0.0.20250525 (2025-05-25)

Update `grpcio` stub to import `grpc.aio` ([#14132](https://github.com/python/typeshed/pull/14132))

## 1.0.0.20250506 (2025-05-06)

Extract grpcio plugins ([#13896](https://github.com/python/typeshed/pull/13896))

Run Black after grpcio merge ([#13944](https://github.com/python/typeshed/pull/13944))

grpc `_CallIterator` is an iterator ([#13925](https://github.com/python/typeshed/pull/13925))

stubtest-complete grpcio plugins ([#13932](https://github.com/python/typeshed/pull/13932))

## 1.0.0.20250429 (2025-04-29)

Remove Any in `stubs/grpcio/grpc_status/rpc_status.pyi` ([#13895](https://github.com/python/typeshed/pull/13895))

## 1.0.0.20250426 (2025-04-26)

Import gRPC stubs from the grpc-stubs project ([#11204](https://github.com/python/typeshed/pull/11204))

