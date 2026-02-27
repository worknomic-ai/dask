## Dependency Management

CI configuration requires `python-cityhash` for consistent hashing behavior during tests. Additionally, `scikit-image` must be explicitly pinned in Windows environments to prevent CI flakiness caused by upstream instability.

## Import Conventions

Modules adding CLI functionality should minimize top-level imports (lazy loading) to prevent slowing down the startup time of the main `dask` command.

## Pandas Compatibility

Deprecation warnings for Pandas-aligned operations must be consistent across all argument types. For example, `Series.rename(..., inplace=True)` triggers a warning regardless of whether the index argument is a scalar, list, dict, or callable, ensuring comprehensive coverage of deprecated usage patterns.

## Testing Standards

CLI commands are verified using `click.testing.CliRunner` to simulate command execution and validate output formats and error handling.
