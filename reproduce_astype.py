import pandas as pd
import dask.dataframe as dd
import numpy as np

def test_astype_categorical_metadata():
    pdf = pd.DataFrame({"a": [1, 2, 3, 1, 2]})
    ddf = dd.from_pandas(pdf, npartitions=2)
    
    # astype to category (unknown categories)
    ddf_cat = ddf.astype("category")
    print(f"DType: {ddf_cat.a.dtype}")
    print(f"Known categories: {ddf_cat.a.cat.known}")
    
    # astype to known category
    cat_dtype = pd.CategoricalDtype(categories=[1, 2, 3, 4])
    ddf_known = ddf.astype({"a": cat_dtype})
    print(f"Known DType: {ddf_known.a.dtype}")
    print(f"Known categories (known): {ddf_known.a.cat.known}")
    assert ddf_known.a.cat.known == True
    
    # astype to unknown category via dict
    ddf_unknown_dict = ddf.astype({"a": "category"})
    print(f"Unknown DType (dict): {ddf_unknown_dict.a.dtype}")
    print(f"Known categories (dict): {ddf_unknown_dict.a.cat.known}")
    assert ddf_unknown_dict.a.cat.known == False

    # Mixed types dict
    pdf2 = pd.DataFrame({"a": [1, 2, 3], "b": [4.0, 5.0, 6.0]})
    ddf2 = dd.from_pandas(pdf2, npartitions=2)
    ddf2_new = ddf2.astype({"a": "category", "b": "int64"})
    print(f"Mixed DTypes: {ddf2_new.dtypes}")
    assert ddf2_new.a.dtype == "category"
    assert ddf2_new.b.dtype == "int64"
    assert ddf2_new.a.cat.known == False

if __name__ == "__main__":
    test_astype_categorical_metadata()
