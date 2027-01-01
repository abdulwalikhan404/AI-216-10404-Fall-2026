# Lab 08 — Data Preprocessing & Exploratory Data Analysis (EDA)

## Student Information
- **Name:** Abdul Wali Khan
- **Student ID:** 10404
- **Semester:** 3rd Semester, BS Artificial Intelligence (BSAI)

## Environment
- **Packages:** `pandas`, `numpy`, `matplotlib`
- **How to run:** Place `study_space_observations.csv` inside `labs/week08/data/`, then run scripts from repository root (e.g. `python labs/week08/task08_eda_pipeline/main.py`).

## Tasks Completed
1. `task01_audit.py` — Initial schema, missingness, category variants, and duplicate profiling
2. `task02_missing_values.py` — Strategy comparison on teaching example + dataset missingness review
3. `task03_duplicates.py` — Exact duplicate rows vs. conflicting `observation_id` vs. repeated `space_id`
4. `task04_validation.py` — Category normalization, domain validation, and boundary assertions
5. `task05_statistics.py` — Descriptive statistics, grouped summary, and IQR outlier flags
6. `task06_visualization.py` — Histogram, boxplot, and scatter plot saved under `outputs/plots/`
7. `task07_features.py` — One-hot indicators, missingness flags, median imputation copy, min-max & z-score scaling
8. `task08_eda_pipeline/` — `audit.py`, `preprocess.py`, `explore.py`, and `main.py`

## Policy & Engineering Decisions
- **Audit before cleaning:** Raw data is read with string IDs and never modified or overwritten.
- **Deterministic duplicate policy:** First occurrence wins for exact duplicates and conflicting `observation_id` records. Repeated `space_id` values across different dates/hours are legitimate observations.
- **Missingness policy:** Missing `occupied_seats` invalidates a row; missing optional `noise_db` and `temperature_c` values are preserved with Boolean missingness indicators (`noise_was_missing`, `temperature_was_missing`).
- **Outlier awareness:** High-but-valid readings (`OBS-022`, `OBS-027`) are retained and flagged for investigation rather than auto-deleted.

## AI Usage Log

### Tool Used
AI Assistant (Gemini)

### What I Asked
- Generate the complete AI-216 Lab 08 folder structure (`labs/week08/`), all Python scripts for Tasks 1–8, and `README.md` packaged as a ZIP archive.

### What I Used
- Scripts `task01` through `task07`, modular `task08_eda_pipeline/` (`audit.py`, `preprocess.py`, `explore.py`, `main.py`), and Week 8 documentation.

### What I Verified or Changed Myself
- Syntax-checked all Python modules cleanly and ran `task04_validation.py` boundary rule logic against synthetic test rows.
