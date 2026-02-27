## GroupBy Mechanics

`GroupBy.cov` blindly attempts to drop grouping columns from numeric data, leading to `KeyError` if the grouper is non-numeric. Also, logic using `grouper_dispatch` in cumulative aggregations has known stability issues; referencing `by` directly is currently preferred.

## Indexing

`dask.dataframe.Index` creation and validation logic handles numpy numeric dtypes (e.g., `np.int64`) inconsistently compared to standard Python types, requiring specific verification steps.

## Parquet Partitioning

The `ArrowDatasetEngine` in Dask has a behavior where it forcibly converts partition columns to `pd.Categorical` by default, even for native types like integers. Preserving the original dtype requires explicit logic to check the `categories` argument or bypass this automatic conversion.

## Parquet Statistics

Parquet row group metadata may contain `None` for min/max statistics. Filtering logic interacting with PyArrow must explicitly handle missing statistics by treating them as 'unknown' (conservatively including the data) rather than assuming values exist, which leads to crashes.

## Refactoring Risks

Modifying `dask.utils.Dispatch` carries a high risk of introducing deadlocks. Updates to dispatch utilities or lazy loading logic must be strictly audited for thread-safety interactions.
