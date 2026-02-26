import pandas as pd
import dask.dataframe as dd
import numpy as np

def test_immutability():
    print("Testing DataFrame immutability...")
    df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
    ddf = dd.from_pandas(df, npartitions=2)
    
    df.iloc[0, 0] = 100
    df['c'] = [7, 8, 9]
    
    computed = ddf.compute()
    print(f"Computed Dask DataFrame:\n{computed}")
    
    assert computed.iloc[0, 0] == 1
    assert 'c' not in computed.columns
    print("DataFrame immutability verified!")

def test_series_immutability():
    print("\nTesting Series immutability...")
    s = pd.Series([1, 2, 3], name='a')
    ds = dd.from_pandas(s, npartitions=2)
    
    s.iloc[0] = 100
    
    computed = ds.compute()
    print(f"Computed Dask Series:\n{computed}")
    
    assert computed.iloc[0] == 1
    print("Series immutability verified!")

if __name__ == "__main__":
    test_immutability()
    test_series_immutability()
