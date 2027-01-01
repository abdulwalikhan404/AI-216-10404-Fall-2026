"""Lab 08 - Task 6: Exploratory Data Analysis with Visualizations."""

from pathlib import Path
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent / "task08_eda_pipeline"))
from explore import generate_eda_plots
from preprocess import reconcile_and_validate

WEEK08_DIR = Path(__file__).resolve().parent
DATA_PATH = WEEK08_DIR / "data" / "study_space_observations.csv"
PLOTS_DIR = WEEK08_DIR / "outputs" / "plots"


def main() -> None:
    df = pd.read_csv(DATA_PATH, dtype={"observation_id": "string", "space_id": "string"})
    valid_df, _, _ = reconcile_and_validate(df)
    saved_plots = generate_eda_plots(valid_df, PLOTS_DIR)
    print("Saved EDA plots:")
    for p in saved_plots:
        print("-", p)


if __name__ == "__main__":
    main()
