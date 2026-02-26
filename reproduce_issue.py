import pytest
import pandas as pd
import dask.dataframe as dd
import warnings
from dask.dataframe.core import Series

def test_series_rename_inplace_warning():
    s = pd.Series([1, 2, 3], index=['a', 'b', 'c'], name='foo')
    ds = dd.from_pandas(s, npartitions=2)
    
    # Test renaming name with inplace=True
    with pytest.warns(FutureWarning, match="The 'inplace' argument is deprecated") as record:
        ds.rename('bar', inplace=True)
    
    # Test renaming index with inplace=True
    with pytest.warns(FutureWarning, match="The 'inplace' argument is deprecated") as record:
        ds.rename(index={'a': 'A'}, inplace=True)

if __name__ == "__main__":
    s = pd.Series([1, 2, 3], index=['a', 'b', 'c'], name='foo')
    ds = dd.from_pandas(s, npartitions=2)
    
    print("Testing renaming name with inplace=True:")
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        ds.rename('bar', inplace=True)
        for warning in w:
            print(f"{warning.category.__name__}: {warning.message}")

    print("\nTesting renaming index with inplace=True:")
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        ds.rename(index={'a': 'A'}, inplace=True)
        for warning in w:
            print(f"{warning.category.__name__}: {warning.message}")
