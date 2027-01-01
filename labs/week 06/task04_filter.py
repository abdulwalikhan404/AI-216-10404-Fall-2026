"""Lab 06 - Task 4: Filtering Real Records."""

from pathlib import Path

import pandas as pd

HEAVY_MASS_G = 4500
DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"
penguins = pd.read_csv(DATA_PATH)

# Part A — Single Conditions
biscoe = penguins[penguins["island"] == "Biscoe"]
heavy = penguins[penguins["body_mass_g"] >= HEAVY_MASS_G]
adelie = penguins[penguins["species"] == "Adelie"]

print("=== Part A: Single Conditions ===")
print(f"Biscoe island count: {len(biscoe)}")
print(biscoe.head(3))
print(f"\nBody mass >= {HEAVY_MASS_G}g count: {len(heavy)}")
print(heavy.head(3))
print(f"\nAdelie species count: {len(adelie)}")
print(adelie.head(3))

# Part B — Compound Conditions
gentoo_heavy = penguins[
    (penguins["species"] == "Gentoo") & (penguins["body_mass_g"] >= 5000)
]
dream_or_biscoe = penguins[penguins["island"].isin(["Dream", "Biscoe"])]
long_flipper_light = penguins[
    (penguins["flipper_length_mm"] >= 200) & (penguins["body_mass_g"] < HEAVY_MASS_G)
]

print("\n=== Part B: Compound Conditions ===")
print(f"Gentoo & body_mass_g >= 5000: {len(gentoo_heavy)}")
print(f"Island in ['Dream', 'Biscoe']: {len(dream_or_biscoe)}")
print(f"Flipper >= 200mm & body_mass_g < {HEAVY_MASS_G}g: {len(long_flipper_light)}")

# Part C — Safe Subset
heavy_copy = heavy.copy()
heavy_copy["heavy_penguin"] = heavy_copy["body_mass_g"] >= HEAVY_MASS_G

print("\n=== Part C: Safe Subset Verification ===")
print("'heavy_penguin' in heavy_copy.columns:", "heavy_penguin" in heavy_copy.columns)
print("'heavy_penguin' in penguins.columns:", "heavy_penguin" in penguins.columns)
