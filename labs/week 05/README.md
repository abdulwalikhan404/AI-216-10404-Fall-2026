# Lab 05 — NumPy & Numerical Computing for AI

## Student Information
- **Name:** Abdul Wali Khan
- **Student ID:** 10404
- **Semester:** 3rd Semester, BS Artificial Intelligence (BSAI)

## Environment
- **Python version:** Python 3.x
- **NumPy version:** Verified via `python -c "import numpy as np; print(np.__version__)"`

## Concepts Practiced
- NumPy arrays, attributes (`shape`, `ndim`, `size`, `dtype`), and array creation
- Indexing, slicing (1D vs 2D), and reshaping
- Aliasing, slice views, and independent copies (`.copy()`)
- Vectorization and numerical data types (`uint8` vs `float64`)
- Broadcasting and aggregations along `axis=0` and `axis=1`
- Boolean masks (`&`, `|`), validation, and `np.where()`
- Safe min-max feature scaling (handling constant zero-span features)
- Matrix multiplication (`@`) vs element-wise multiplication (`*`)
- Modular sensor feature preparation workflow

## Tasks Completed
1. `task01_array_basics.py` — Lists vs NumPy arrays, attributes, and array creation
2. `task02_indexing_shapes.py` — Matrix inspection, 1D/2D indexing & slicing, reshaping
3. `task03_views_copies.py` — Views vs independent copies in 1D and 2D arrays
4. `task04_vectorization.py` — Loop vs vectorized temperature conversion, score adjustments, pixel scaling
5. `task05_broadcasting_aggregation.py` — `axis=0`/`axis=1` summaries, centering, incompatible shape handling
6. `task06_masks_conditions.py` — Confidence validation masks, `np.where()`, boundary checks
7. `task07_feature_calculations.py` — Safe min-max scaling and weighted linear score (`@`)
8. `task08_sensor_pipeline/` — `sensor_utils.py` and `main.py` modular pipeline
9. `optional_benchmark.py` — Timing comparison of list comprehension vs NumPy multiplication

## View vs Copy (Task 3)
- `b = a` creates an **alias** (both names point to the same array object).
- `b = a[:3]` creates a **view** (shares memory with `a`, so mutating `b` mutates `a`).
- `b = a[:3].copy()` creates an **independent copy** (safe to modify without affecting `a`).

## Shape Reasoning (Tasks 5 & 8)
- `features`: `(4, 3)` — 4 samples, 3 features
- `features.mean(axis=0)`: `(3,)` — mean per feature column
- `features.mean(axis=1)`: `(4,)` — mean per sample row
- `row_offsets.reshape((4, 1))`: `(4, 1)` — broadcasts cleanly across 3 columns
- Task 8 `raw_sensor_data`: `(8, 3)` -> `cleaned_data`: `(5, 3)` -> `scaled_data`: `(5, 3)`

## Sensor Pipeline Design (Task 8)
- `clean_sensor_rows`: combines all three valid-range masks with `&` and returns a `.copy()`.
- `summarize_features`: returns feature-wise mean, min, and max arrays of shape `(3,)`, raising `ValueError` on empty input.
- `minmax_scale`: handles constant columns safely via `np.where(span == 0.0, 0.0, ...)`, raising `ValueError` on empty input.
- `flag_for_review`: flags rows where `temperature_C > 27` OR `vibration_score >= 0.70` using `|`.

## AI Engineering Relevance
NumPy is the numerical backbone of AI workflows: feature matrices represent samples and features cleanly, vectorization speeds up preprocessing, Boolean masks enforce data quality, and safe scaling prevents `NaN`/`inf` from breaking model training or inference.

## AI Usage Log

### Tool Used
AI Assistant (Gemini)

### What I Asked
- Generate the complete AI-216 Lab 05 folder structure (`labs/week05/`), all task scripts, the modular `task08_sensor_pipeline/`, optional benchmark, and `README.md`.

### What I Used
- Complete Python scripts, `sensor_utils.py`, `main.py`, and Week 5 documentation.

### What I Verified or Changed Myself
- Executed every script to confirm outputs, array shapes, finite checks, and sanity checks.
