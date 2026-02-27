import click


@click.group()
def config():
    """Interact with dask configuration."""
    pass


@config.command(name="list")
def list_config():
    """Print the current configuration."""
    import yaml
    from dask import config as dask_config

    print(yaml.dump(dask_config.config, default_flow_style=False))


@config.command(name="get")
@click.argument("key")
def get_config(key):
    """Print a specific configuration value."""
    import yaml
    from dask import config as dask_config

    try:
        value = dask_config.get(key)
        if isinstance(value, (dict, list)):
            print(yaml.dump(value, default_flow_style=False))
        else:
            print(value)
    except (KeyError, TypeError, IndexError):
        raise click.ClickException(f"Section not found: {key}")
