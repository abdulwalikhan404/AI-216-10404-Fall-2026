"""Lab 06 - Task 3: Selecting Rows and Columns (.loc vs .iloc)."""

from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
penguins = pd.read_csv(DATA_PATH)

# Part A — Column Selection
species_series = penguins["species"]
subset_df = penguins[["species", "island", "body_mass_g"]]

print("=== Part A: Column Selection ===")
print("species shape:", species_series.shape, "| type:", type(species_series))
print("subset_df shape:", subset_df.shape, "| type:", type(subset_df))

# Part B — .iloc Versus .loc
print("\n=== Part B: .iloc vs .loc ===")
print("First 5 rows (.iloc[:5]):")
print(penguins.iloc[:5])

print("\nFirst 3 rows, first 2 cols (.iloc[:3, :2]):")
print(penguins.iloc[:3, :2])

gentoo_subset = penguins.loc[
    penguins["species"] == "Gentoo",
    ["species", "island", "body_mass_g"],
]
print("\nGentoo subset (first 5 rows):")
print(gentoo_subset.head())
print("First 5 index labels of Gentoo subset:", gentoo_subset.index[:5].tolist())

first_label = gentoo_subset.index[0]
print("\nFirst Gentoo record by position (.iloc[0]):")
print(gentoo_subset.iloc[0])
print(f"\nFirst Gentoo record by label (.loc[{first_label}]):")
print(gentoo_subset.loc[first_label])

gentoo_reset = gentoo_subset.reset_index(drop=True)
print("\nFirst 5 index labels after reset_index(drop=True):", gentoo_reset.index[:5].tolist())
