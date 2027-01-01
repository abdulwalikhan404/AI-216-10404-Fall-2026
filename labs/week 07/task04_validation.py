"""Lab 08 - Task 4: Categories, Types, and Domain Validation."""

from pathlib import Path
import sys

import pandas as pd

# Allow importing from task08_eda_pipeline/preprocess.py
sys.path.insert(0, str(Path(__file__).resolve().parent / "task08_eda_pipeline"))
from preprocess import normalize_space_type, reconcile_and_validate

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"


def main() -> None:
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    valid_df, excluded_df, stats = reconcile_and_validate(df)

    print("=== Validation Summary ===")
    for k, v in stats.items():
        print(f"{k}: {v}")

    print("\nCanonical space_type counts in valid_df:")
    print(valid_df["space_type"].value_counts())

    print("\nExcluded rows and reasons:")
    print(excluded_df[["source_row", "observation_id", "reason"]])

    # Part D — Boundary Rule Tests
    boundary_tests = pd.DataFrame([
        {"observation_id": "T-01", "space_id": "Q1", "space_type": " quiet zone ", "observed_date": "2026-10-01", "hour": 8, "occupied_seats": 0, "seat_capacity": 10, "noise_db": 35.0, "temperature_c": 21.0},
        {"observation_id": "T-02", "space_id": "G1", "space_type": "GROUP", "observed_date": "2026-10-01", "hour": 10, "occupied_seats": 10, "seat_capacity": 10, "noise_db": None, "temperature_c": 22.0},
        {"observation_id": "T-03", "space_id": "Q1", "space_type": "quiet", "observed_date": "2026-10-01", "hour": 9, "occupied_seats": -1, "seat_capacity": 10, "noise_db": 35.0, "temperature_c": 21.0},
        {"observation_id": "T-04", "space_id": "C1", "space_type": "computer lab", "observed_date": "2026-10-01", "hour": 11, "occupied_seats": 12, "seat_capacity": 10, "noise_db": 50.0, "temperature_c": 22.0},
        {"observation_id": "T-05", "space_id": "Q1", "space_type": "quiet", "observed_date": "2026-10-01", "hour": 12, "occupied_seats": 5, "seat_capacity": 10, "noise_db": 10.0, "temperature_c": 21.0},
        {"observation_id": "T-06", "space_id": "E1", "space_type": "event", "observed_date": "2026-10-01", "hour": 13, "occupied_seats": 5, "seat_capacity": 10, "noise_db": 40.0, "temperature_c": 21.0},
    ])
    t_valid, t_excl, _ = reconcile_and_validate(boundary_tests)
    print("\n=== Boundary Test Verification ===")
    print("Valid boundary IDs:   ", t_valid["observation_id"].tolist())
    print("Excluded boundary IDs:", t_excl["observation_id"].tolist())
    assert set(t_valid["observation_id"]) == {"T-01", "T-02"}
    assert set(t_excl["observation_id"]) == {"T-03", "T-04", "T-05", "T-06"}
    print("All boundary assertions passed.")


if __name__ == "__main__":
    main()
