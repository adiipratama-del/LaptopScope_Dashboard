import pandas as pd

def calculate_specification_score(
    df: pd.DataFrame,
    cpu_col: str,
    gpu_col: str,
    ram_col: str,
    storage_col: str,
) -> pd.Series:
    """
    Starter implementation of equal-weight percentile scoring.
    Column names must be passed from the finalized data dictionary.
    Missing-value policy must be agreed before production use.
    """
    selected = df[[cpu_col, gpu_col, ram_col, storage_col]].copy()
    percentiles = selected.rank(pct=True)
    return percentiles.mean(axis=1)

def calculate_relative_value_score(
    specification_score: pd.Series,
    price_percentile: pd.Series,
) -> pd.Series:
    return specification_score - price_percentile
