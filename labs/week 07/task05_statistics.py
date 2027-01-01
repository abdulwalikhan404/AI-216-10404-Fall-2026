"""Lab 08 - Task 5: Descriptive Statistics and Outlier Awareness."""

from pathlib import Path
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent / "task08_eda_pipeline"))
from explore import compute_descriptive_stats, flag_iqr_outliers, summarize_by_space_type
from preprocess import reconcile_and_validate

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"


def main() -> None:
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    valid_df, _, _ = reconcile_and_validate(df)

    print("=== Part B: Descriptive Statistics ===")
    stats_df = compute_descriptive_stats(valid_df)
    print(stats_df.round(3))

    print("\n=== Part C: Grouped Summary by Canonical space_type ===")
    grouped = summarize_by_space_type(valid_df)
    print(grouped.round(3))

    print("\n=== Part D: IQR Outlier Flags (noise_db) — Flagged, NOT Deleted ===")
    outliers = flag_iqr_outliers(valid_df, "noise_db")
    if outliers.empty:
        print("No IQR outliers detected in noise_db.")
    else:
        print(outliers[["observation_id", "space_id", "space_type", "noise_db"]])


if __name__ == "__main__":
    main()
