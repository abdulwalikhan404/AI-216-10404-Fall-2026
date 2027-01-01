"""Lab 06 - Task 5: Data Types and Column Transformations."""

from pathlib import Path

import pandas as pd

# Part A — Numeric Text Is Not Always Numeric
raw_records = pd.DataFrame({
    "species": [" adelie ", "GENTOO", "Adelie", "Chinstrap"],
    "mass_text": ["3750", "4200", "not recorded", None],
})

print("=== Part A: Messy Text Transformation ===")
print("Original dtypes:\n", raw_records.dtypes)
print("Original missing counts:\n", raw_records.isna().sum())

cleaned_records = raw_records.copy()
cleaned_records["species"] = cleaned_records["species"].str.strip().str.title()
cleaned_records["mass_g"] = pd.to_numeric(cleaned_records["mass_text"], errors="coerce")

print("\nCleaned records:")
print(cleaned_records)
print("Cleaned dtypes:\n", cleaned_records.dtypes)
print("Note: 'not recorded' and None became NaN (missing) instead of 0.")

# Part B & C — Feature Columns on Real Dataset (using .assign)
DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
penguins = pd.read_csv(DATA_PATH)

valid_depth = penguins["bill_depth_mm"].where(penguins["bill_depth_mm"] > 0)
penguins_transformed = penguins.copy().assign(
    body_mass_kg=lambda df: df["body_mass_g"] / 1000.0,
    flipper_length_cm=lambda df: df["flipper_length_mm"] / 10.0,
    bill_ratio=lambda df: df["bill_length_mm"] / valid_depth,
)

print("\n=== Part B & C: Transformed Penguin Columns ===")
new_cols = ["body_mass_kg", "flipper_length_cm", "bill_ratio"]
print(penguins_transformed[["species"] + new_cols].head(5))
print("\nNew column dtypes:")
print(penguins_transformed[new_cols].dtypes)
