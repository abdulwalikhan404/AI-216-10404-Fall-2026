"""Lab 08 - Task 7: Encoding, Scaling, and Reproducibility."""

from pathlib import Path
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent / "task08_eda_pipeline"))
from preprocess import reconcile_and_validate

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"


def minmax_scale_series(s: pd.Series) -> pd.Series:
    s_min = s.min()
    s_max = s.max()
    span = s_max - s_min
    if pd.isna(span) or span == 0:
        return pd.Series(np.where(s.isna(), np.nan, 0.0), index=s.index)
    return (s - s_min) / span


def standardize_series(s: pd.Series) -> pd.Series:
    mean = s.mean()
    std = s.std()
    if pd.isna(std) or std == 0:
        return pd.Series(np.where(s.isna(), np.nan, 0.0), index=s.index)
    return (s - mean) / std


def main() -> None:
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    valid_df, _, _ = reconcile_and_validate(df)

    # Part A — One-Hot Encoding (retaining original space_type)
    dummies = pd.get_dummies(valid_df["space_type"], prefix="type", dtype=int)
    encoded_df = pd.concat([valid_df, dummies], axis=1)
    print("=== Part A: One-Hot Indicator Columns ===")
    print("Dummy columns:", dummies.columns.tolist())
    print("Row count preserved:", len(encoded_df) == len(valid_df))

    # Part B — Median-Imputed Copy (missingness indicators already created before filling)
    imputed_df = encoded_df.copy()
    noise_median = imputed_df["noise_db"].median()
    temp_median = imputed_df["temperature_c"].median()
    imputed_df["noise_db"] = imputed_df["noise_db"].fillna(noise_median)
    imputed_df["temperature_c"] = imputed_df["temperature_c"].fillna(temp_median)

    print("\n=== Part B: Missingness Flags & Imputation ===")
    print(f"Overall medians used -> noise_db: {noise_median:.2f}, temperature_c: {temp_median:.2f}")
    print("Original valid_df still preserves NaNs in noise_db:", int(valid_df["noise_db"].isna().sum()))

    # Part C — Min-Max Scaling & Standardization (on noise_db)
    imputed_df["noise_minmax"] = minmax_scale_series(imputed_df["noise_db"])
    imputed_df["noise_zscore"] = standardize_series(imputed_df["noise_db"])
    print("\n=== Part C: Scaled noise_db Preview ===")
    print(imputed_df[["observation_id", "noise_db", "noise_was_missing", "noise_minmax", "noise_zscore"]].head(5).round(3))


if __name__ == "__main__":
    main()
