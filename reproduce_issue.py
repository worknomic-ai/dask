import pandas as pd
import dask.dataframe as dd
import numpy as np

def test_from_pandas_immutability():
    pdf = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
    ddf = dd.from_pandas(pdf, npartitions=2)
    
    # Modify original pandas dataframe
    pdf.iloc[0, 0] = 100
    
    computed = ddf.compute()
    print("Computed Dask DataFrame:")
    print(computed)
    
    if computed.iloc[0, 0] == 100:
        print("ISSUE REPRODUCED: Dask DataFrame reflects changes in original Pandas DataFrame")
    else:
        print("ISSUE NOT REPRODUCED: Dask DataFrame is immutable")

if __name__ == "__main__":
    test_from_pandas_immutability()
