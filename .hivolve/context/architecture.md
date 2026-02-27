## CLI Entry Points

CLI subcommands (such as `dask config`) are registered via `setup.cfg` entry points and are lazily loaded to reduce startup time.

## Concurrency

There is a currently identified discrepancy between the architectural definition of `Dispatch` thread-safety and the actual implementation. Developers should verify thread-safety assumptions when working with `Dispatch` components.

## Configuration Management

Configuration hierarchy enforces that User Config overrides Defaults, and New Defaults override Old Defaults. The CLI provides `list` (YAML) and `get` (dot-notation) commands to inspect the active configuration.

## Extensibility Patterns

CLI plugins must be loaded lazily to ensure performance, but the registration mechanism requires explicit thread-safety to avoid race conditions during concurrent access.

## IO Backends

Dask is aligning with Pandas 2.0 by introducing `dtype_backend` (supporting 'pyarrow' or 'numpy_nullable') for DataFrame creation and I/O. This replaces the legacy `use_nullable_dtypes` argument, which is being deprecated.

## Random Number Generation

`dask.array` is transitioning from the legacy `numpy.random.RandomState` to `numpy.random.Generator`. New implementations should use a Dask-compatible `default_rng` that returns lazy Dask arrays.
