"""Lab 08 - Task 3: Exact Duplicates vs Conflicting Identifiers."""

from pathlib import Path

import pandas as pd

DATA_PATH = Path(__file__).resolve().parent / "data" / "study_space_observations.csv"


def main() -> None:
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    df["source_row"] = range(1, len(df) + 1)

    print(f"Original dataset rows: {len(df)}")

    # Part A — Exact Duplicate Records
    exact_mask = df.drop(columns=["source_row"]).duplicated(keep="first")
    exact_dupes = df.loc[exact_mask, ["source_row", "observation_id"]].copy()
    exact_dupes["reason"] = "exact_duplicate"

    dedup_exact = df.loc[~exact_mask].copy()
    print(f"After exact-row deduplication: {len(dedup_exact)} rows")
    print("Exact duplicates excluded:")
    print(exact_dupes)

    # Part B — Conflicting observation_id
    id_conflict_mask = dedup_exact.duplicated(subset=["observation_id"], keep="first")
    id_conflicts = dedup_exact.loc[id_conflict_mask, ["source_row", "observation_id"]].copy()
    id_conflicts["reason"] = "conflicting_observation_id"

    reconciled = dedup_exact.loc[~id_conflict_mask].copy()
    print(f"\nAfter resolving conflicting IDs (first occurrence wins): {len(reconciled)} rows")
    print("Conflicting-ID rows excluded:")
    print(id_conflicts)

    # Part C — Legitimate Repeated space_id
    space_counts = reconciled["space_id"].value_counts()
    repeated_spaces = space_counts[space_counts > 1]
    print("\n=== Part C: Legitimate Repeated space_id Values ===")
    print(repeated_spaces.head(5))
    if not repeated_spaces.empty:
        sample_space = repeated_spaces.index[0]
        print(f"\nSample observations for space_id={sample_space} (not duplicates):")
        print(reconciled.loc[reconciled["space_id"] == sample_space, ["observation_id", "space_id", "observed_date", "hour"]])


if __name__ == "__main__":
    main()
