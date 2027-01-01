"""Lab 06 - Task 2: Load and Inspect a Real Dataset (CSV & JSON)."""

from io import StringIO
from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "penguins.csv"

# Part A — Read the CSV
penguins = pd.read_csv(DATA_PATH)

print("=== Part A: Palmer Penguins Inspection ===")
print("First 5 rows:")
print(penguins.head(5))
print("\nLast 3 rows:")
print(penguins.tail(3))
print(f"\nShape: {penguins.shape[0]} rows x {penguins.shape[1]} columns")
print("Columns:", penguins.columns.tolist())
print("\nData types:")
print(penguins.dtypes)
print("\nInfo:")
penguins.info()
print("\nNumerical summary (.describe()):")
print(penguins.describe())

# Part C — Read JSON Records
json_text = """[
  {"event_id": "e01", "category": "question", "duration_ms": 180},
  {"event_id": "e02", "category": "feedback", "duration_ms": 260},
  {"event_id": "e03", "category": "question", "duration_ms": 210}
]"""

events_df = pd.read_json(StringIO(json_text))
print("\n=== Part C: JSON Records ===")
print(events_df)
print("Shape:", events_df.shape)
print("Columns:", events_df.columns.tolist())
