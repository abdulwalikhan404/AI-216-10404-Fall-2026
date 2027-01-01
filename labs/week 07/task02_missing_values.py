"""Lab 08 - Task 2: Missing Values and Defensible Treatment."""

from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"


def main() -> None:
    # Part A — Small Teaching Example
    example = pd.DataFrame({
        "room": ["Q101", "Q102", "G201", "C301"],
        "noise_db": [38.0, None, 55.0, 90.0],
        "occupied_seats": [8, 10, None, 15],
    })

    print("=== Part A: Missing-Value Strategy Comparison ===")
    print("Original rows:", len(example))
    print(example)

    dropped_occupied = example.dropna(subset=["occupied_seats"]).copy()
    print(f"\nAfter dropping missing occupied_seats: {len(dropped_occupied)} rows")
    print(dropped_occupied)

    filled_noise = example.copy()
    filled_noise["noise_was_missing"] = filled_noise["noise_db"].isna()
    median_noise = filled_noise["noise_db"].median()
    filled_noise["noise_db"] = filled_noise["noise_db"].fillna(median_noise)
    print(f"\nAfter median-filling noise_db (median={median_noise:.1f}): {len(filled_noise)} rows")
    print(filled_noise)

    # Part B — Examine Provided Dataset
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    print("\n=== Part B: Missingness in study_space_observations.csv ===")
    for col in ["occupied_seats", "noise_db", "temperature_c"]:
        n_miss = int(df[col].isna().sum())
        print(f"{col}: {n_miss} missing ({n_miss / len(df) * 100:.2f}%)")
    print(f"Rows dropped by naive df.dropna(): {len(df) - len(df.dropna())} of {len(df)}")
    print("Note: Final imputation is deferred until after Tasks 3-4 deduplication & validation.")


if __name__ == "__main__":
    main()
