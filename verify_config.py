
import dask.config
import os
import yaml

def test_update_defaults_overrides_old():
    print("Testing: update_defaults overrides old defaults...")
    dask.config.config.clear()
    dask.config.defaults.clear()
    
    # Set initial default
    dask.config.update_defaults({"foo": "old_default"})
    assert dask.config.get("foo") == "old_default", f"Expected old_default, got {dask.config.get('foo')}"
    
    # Update with new default
    dask.config.update_defaults({"foo": "new_default"})
    
    # Should be new_default
    val = dask.config.get("foo")
    if val != "new_default":
        print(f"FAILURE: Expected 'new_default', got '{val}'")
        return False
    print("SUCCESS")
    return True

def test_user_config_overrides_defaults():
    print("\nTesting: User config overrides defaults...")
    dask.config.config.clear()
    dask.config.defaults.clear()
    
    # Simulate user config via environment variable
    os.environ["DASK_FOO"] = "user_value"
    try:
        dask.config.refresh() # Load env vars
        
        # Set default
        dask.config.update_defaults({"foo": "default_value"})
        
        # Should still be user_value
        val = dask.config.get("foo")
        if val != "user_value":
            print(f"FAILURE: Expected 'user_value', got '{val}'")
            return False
            
        print("SUCCESS")
        return True
    finally:
        del os.environ["DASK_FOO"]

def test_update_defaults_does_not_override_user_config():
    print("\nTesting: update_defaults does not override user config...")
    dask.config.config.clear()
    dask.config.defaults.clear()
    
    # Set default
    dask.config.update_defaults({"foo": "default_value"})
    
    # User overrides it
    dask.config.set({"foo": "user_value"})
    
    # Update default again
    dask.config.update_defaults({"foo": "new_default_value"})
    
    # Should still be user_value
    val = dask.config.get("foo")
    if val != "user_value":
        print(f"FAILURE: Expected 'user_value', got '{val}'")
        return False
        
    print("SUCCESS")
    return True

def test_refresh_precedence():
    print("\nTesting: refresh precedence...")
    dask.config.config.clear()
    dask.config.defaults.clear()
    
    # 1. Defaults
    dask.config.defaults.append({"foo": "default_1"})
    dask.config.defaults.append({"foo": "default_2"})
    
    # 2. Env vars
    os.environ["DASK_BAR"] = "env_value"
    
    dask.config.refresh()
    
    # foo should be default_2 (newer default overrides older)
    foo_val = dask.config.get("foo")
    if foo_val != "default_2":
        print(f"FAILURE: Expected 'default_2', got '{foo_val}'")
        return False

    # bar should be env_value
    bar_val = dask.config.get("bar")
    if bar_val != "env_value":
        print(f"FAILURE: Expected 'env_value', got '{bar_val}'")
        return False
        
    print("SUCCESS")
    return True

if __name__ == "__main__":
    results = [
        test_update_defaults_overrides_old(),
        test_user_config_overrides_defaults(),
        test_update_defaults_does_not_override_user_config(),
        test_refresh_precedence()
    ]
    
    if all(results):
        print("\nALL TESTS PASSED")
    else:
        print("\nSOME TESTS FAILED")
        exit(1)
