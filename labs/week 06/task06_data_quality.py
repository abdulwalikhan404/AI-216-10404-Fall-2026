"""Lab 06 - Task 6: Basic Data-Quality Inspection."""

from pathlib import Path

import pandas as pd

MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
penguins = pd.read_csv(DATA_PATH)


def run_quality_report(df: pd.DataFrame, title: str) -> None:
    print(f"=== {title} ===")
    print(f"Total records: {len(df)}")
    print("Missing values per column:")
    print(df.isna().sum())
    print(f"Exact duplicate rows: {df.duplicated().sum()}")
    print(f"Missing sex values: {df['sex'].isna().sum()}")
    nonpositive_counts = {
        col: int(((df[col].notna()) & (df[col] <= 0)).sum())
        for col in MEASUREMENT_COLUMNS
    }
    print("Nonpositive (<= 0) measurement counts:", nonpositive_counts)
    print("Species categories:", sorted(df["species"].dropna().unique().tolist()))
    print("Island categories:", sorted(df["island"].dropna().unique().tolist()))


if __name__ == "__main__":
    # Part A — Audit Original Data
    run_quality_report(penguins, "Part A: Original Palmer Penguins Audit")

    # Part B — Intentionally Corrupted Test Data
    corrupted = penguins.head(5).copy()
    corrupted.loc[corrupted.index[0], "body_mass_g"] = -100.0
    corrupted.loc[corrupted.index[1], "species"] = "UnknownSpecies"
    corrupted = pd.concat([corrupted, corrupted.iloc[[2]]], ignore_index=True)

    print()
    run_quality_report(corrupted, "Part B: Intentionally Corrupted Test Copy")
