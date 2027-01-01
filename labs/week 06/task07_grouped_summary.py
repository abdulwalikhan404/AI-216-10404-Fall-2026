"""Lab 06 - Task 7: Aggregation and Grouped Summaries."""

from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
penguins = pd.read_csv(DATA_PATH)

# Part A — Overall Summaries
print("=== Part A: Overall Summaries (Unfiltered Dataset) ===")
print(f"Total records: {len(penguins)}")
print(f"Mean body_mass_g: {penguins['body_mass_g'].mean():.2f}")
print(f"Median body_mass_g: {penguins['body_mass_g'].median():.2f}")
print(f"Min flipper_length_mm: {penguins['flipper_length_mm'].min():.2f}")
print(f"Max flipper_length_mm: {penguins['flipper_length_mm'].max():.2f}")
print(f"Non-missing body_mass_g count: {penguins['body_mass_g'].count()}")

# Part B — Frequency Tables
print("\n=== Part B: Frequency Tables ===")
print("Species counts:")
print(penguins["species"].value_counts())
print("\nIsland counts:")
print(penguins["island"].value_counts())
print("\nSex counts (including missing):")
print(penguins["sex"].value_counts(dropna=False))

# Part C — Grouping
species_summary = (
    penguins.groupby("species", as_index=False)
    .agg(
        record_count=("species", "size"),
        mean_body_mass_g=("body_mass_g", "mean"),
        mean_flipper_length_mm=("flipper_length_mm", "mean"),
    )
    .sort_values("mean_body_mass_g", ascending=False)
)

island_summary = (
    penguins.groupby("island", as_index=False)
    .agg(
        observation_count=("island", "size"),
        mean_body_mass_g=("body_mass_g", "mean"),
    )
    .sort_values("mean_body_mass_g", ascending=False)
)

species_island_summary = (
    penguins.groupby(["species", "island"], as_index=False)
    .agg(
        record_count=("species", "size"),
        mean_body_mass_g=("body_mass_g", "mean"),
    )
)

print("\n=== Part C: Grouped Summaries ===")
print("Per-species summary (sorted by mean_body_mass_g desc):")
print(species_summary)
print("\nPer-island summary:")
print(island_summary)
print("\nBy species and island:")
print(species_island_summary)
print("\nNote: .size() counts all rows in a group including NaNs; .count() counts only non-missing values.")
