# Lab 06 — Pandas & Data Manipulation for AI

## Student Information
- **Name:** Abdul Wali Khan
- **Student ID:** 10404
- **Semester:** 3rd Semester, BS Artificial Intelligence (BSAI)

## Environment
- **Python version:** Python 3.x
- **Pandas version:** Verified via `python -c "import pandas as pd; print(pd.__version__)"`
- **How to run:** `python labs/week06/task02_read_inspect.py` (from repository root; ensure `labs/week06/data/penguins.csv` is in place).

## Dataset
- **Source & license:** Palmer Penguins (Horst, Hill, and Gorman, 2020; CC0) via `data/penguins.csv`.
- **Shape:** 344 rows × 8 columns.
- **One observation:** Measurements of a single penguin near Palmer Station, Antarctica.

## Concepts Practiced
- Pandas `Series` and `DataFrame` creation and inspection
- Reading CSV and JSON records (`pd.read_csv`, `pd.read_json`)
- Selecting rows and columns with brackets, `.loc`, and `.iloc`
- Compound Boolean filtering (`&`, `|`, `.isin()`) and safe `.copy()`
- Safe type conversion (`pd.to_numeric(..., errors="coerce")`), `.str` cleaning, and `.assign()`
- Data-quality auditing (`.isna()`, `.duplicated()`, invalid numeric ranges, categories)
- Overall summaries, `.value_counts()`, `.groupby()`, and named `.agg()`
- Modular pipeline design and reproducible CSV exports

## Tasks Completed
1. `task01_series_dataframes.py` — Series and DataFrame creation
2. `task02_read_inspect.py` — CSV and JSON loading and inspection
3. `task03_select_index.py` — `.loc`, `.iloc`, index labels, and `reset_index`
4. `task04_filter.py` — Single and compound Boolean filters and safe `.copy()`
5. `task05_transform.py` — String cleaning, `pd.to_numeric`, derived columns with `.assign()`
6. `task06_data_quality.py` — Audit of original data + intentionally corrupted test copy
7. `task07_grouped_summary.py` — Overall stats, frequencies, and grouped summaries
8. `task08_penguin_pipeline/` — `quality.py`, `transform.py`, and `main.py`

## Key Conceptual Notes
- **`.loc` vs `.iloc`:** `.loc` selects by index/column labels; `.iloc` selects by integer position. After filtering, index labels may no longer be `0, 1, 2, ...`.
- **`.size()` vs `.count()`:** `.size()` counts every row in a group (including `NaN`), while `.count()` counts only non-missing values.
- **Missing vs Invalid:** A missing `sex` value is preserved in `prepare_feature_table()` because only the four numerical measurements are required. Nonpositive measurements (`<= 0`) are flagged separately from missing values.
- **Pipeline Design:** `quality.py` inspects without mutating, `transform.py` filters and computes derived features on a copy, and `main.py` coordinates loading, auditing, transforming, exporting (`index=False`), and re-verifying the CSVs.

## AI Usage Log

### Tool Used
AI Assistant (Gemini)

### What I Asked
- Generate the complete AI-216 Lab 06 folder structure (`labs/week06/`), all Python scripts for Tasks 1–8, and `README.md` packaged as a ZIP archive.

### What I Used
- Scripts `task01` through `task07`, modular `task08_penguin_pipeline/` (`quality.py`, `transform.py`, `main.py`), and Week 6 documentation.

### What I Verified or Changed Myself
- Syntax-checked and ran `task01_series_dataframes.py` and placed the instructor-supplied `data/penguins.csv` locally before running Tasks 2–8.
