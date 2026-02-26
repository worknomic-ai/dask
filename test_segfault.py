import pandas as pd
import dask.dataframe as dd
import pytest

def test_astype_categorical_empty():
    pdf = pd.DataFrame({"a": []}, dtype=int)
    ddf = dd.from_pandas(pdf, npartitions=1)
    
    # This should use _meta_nonempty.astype(dtype) if it's a categorical dtype
    try:
        ddf_cat = ddf.astype("category")
        print("Success (unexpected if it should error?)")
    except Exception as e:
        print(f"Caught expected error: {e}")

if __name__ == "__main__":
    test_astype_categorical_empty()
