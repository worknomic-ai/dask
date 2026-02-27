## Dependency Management

CI configuration requires `python-cityhash` for consistent hashing behavior during tests. Additionally, `scikit-image` must be explicitly pinned in Windows environments to prevent CI flakiness caused by upstream instability.

## Import Conventions

Modules adding CLI functionality should minimize top-level imports (lazy loading) to prevent slowing down the startup time of the main `dask` command.

## Pandas Compatibility

To maintain compatibility with Pandas 2.0, avoid dynamic binding of `to_pydatetime` in `DatetimeAccessor`. Calls to `apply` (both DataFrame and GroupBy) must be audited for strict return type and shape inference to avoid `FutureWarning` or `DeprecationWarning`.

## Testing Standards

CLI commands are verified using `click.testing.CliRunner` to simulate command execution and validate output formats and error handling.
