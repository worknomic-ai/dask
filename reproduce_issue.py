import dask.config

# Setup isolated config and defaults
config = {}
defaults = []

# 1. Register first default
dask.config.update_defaults({"a": 1}, config=config, defaults=defaults)
print(f"After first default: {config}")
assert config["a"] == 1

# 2. Register second default (newer)
# Current behavior: Old default (1) wins.
# Desired behavior: New default (2) wins.
dask.config.update_defaults({"a": 2}, config=config, defaults=defaults)
print(f"After second default: {config}")

if config["a"] == 2:
    print("SUCCESS: Newer default overrode older default.")
else:
    print(f"FAILURE: Older default persisted. Value is {config['a']}")

# 3. Register user config (simulated via env var during refresh)
# User config should override defaults.
dask.config.refresh(paths=[], env={"DASK_A": "3"}, config=config, defaults=defaults)
print(f"After user config refresh: {config}")

if config["a"] == 3:
    print("SUCCESS: User config overrode defaults.")
else:
    print(f"FAILURE: User config did not override. Value is {config['a']}")

# 4. Check refresh behavior with defaults
# If I refresh again without user config, it should revert to the newest default (2).
dask.config.refresh(paths=[], env={}, config=config, defaults=defaults)
print(f"After plain refresh: {config}")

if config["a"] == 2:
    print("SUCCESS: Refresh restored newest default.")
else:
    print(f"FAILURE: Refresh restored older default or something else. Value is {config['a']}")
