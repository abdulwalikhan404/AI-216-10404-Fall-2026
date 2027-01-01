"""Lab 08 - Task 1: Initial Data Quality Audit."""

from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"
REQUIRED_MEASUREMENTS = ["hour", "occupied_seats", "seat_capacity"]
OPTIONAL_MEASUREMENTS = ["noise_db", "temperature_c"]


def main() -> None:
    df = pd.read_csv(
        DATA_PATH,
        dtype={"observation_id": "string", "space_id": "string"},
        keep_default_na=True,
    )

    print("=== Part A: Raw Dataset Overview ===")
    print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
    print("Columns:", df.columns.tolist())
    print("\nData types:")
    print(df.dtypes)
    print("\nFirst 5 rows:")
    print(df.head(5))
    print("\nLast 5 rows:")
    print(df.tail(5))

    print("\nMissing-value count and percentage:")
    missing_count = df.isna().sum()
    missing_pct = (missing_count / len(df) * 100).round(2)
    print(pd.DataFrame({"missing_count": missing_count, "missing_pct": missing_pct}))

    print(f"\nUnique space_id count: {df['space_id'].nunique(dropna=True)}")
    print("Unique space_id values:", sorted(df["space_id"].dropna().unique().tolist()))

    print("\nRaw space_type frequencies (including whitespace/case variants):")
    print(df["space_type"].value_counts(dropna=False))

    print("\n=== Part B: Duplicate & Missingness Breakdown ===")
    exact_dupes = int(df.duplicated(keep="first").sum())
    repeated_ids = int(df.duplicated(subset=["observation_id"], keep="first").sum())
    missing_req = int(df[REQUIRED_MEASUREMENTS].isna().sum().sum())
    missing_opt = int(df[OPTIONAL_MEASUREMENTS].isna().sum().sum())

    print(f"Exact duplicate rows (all columns match): {exact_dupes}")
    print(f"Rows with repeated observation_id:        {repeated_ids}")
    print(f"Missing required measurement cells:       {missing_req}")
    print(f"Missing optional measurement cells:       {missing_opt}")


if __name__ == "__main__":
    main()
