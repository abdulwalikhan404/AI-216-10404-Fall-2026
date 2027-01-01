# Lab 10 — Machine Learning Workflows

## Student Information
- **Name:** Abdul Wali Khan
- **Student ID:** 10404
- **Semester:** 3rd Semester, BS Artificial Intelligence (BSAI)

## Environment & Execution
- **Packages:** `pandas`, `scikit-learn`, `joblib`
- **Run:**
  ```bash
  python labs/week10/lab10_ml_workflow.py
  ```
  (Ensure `Lab10_equipment_inspections.csv` and `Lab10_new_equipment_readings.csv` are placed in `labs/week10/`.)

## Workflow Overview
1. Inspect dataset shape, dtypes, missing values, and class distribution.
2. Separate `X` (dropping `needs_inspection` and `record_id`) and `y` (`needs_inspection`).
3. Perform a stratified 80/20 `train_test_split` with `random_state=42`.
4. Fit a `DummyClassifier(strategy="most_frequent")` baseline.
5. Fit a numeric-only `Pipeline` (`SimpleImputer` + `StandardScaler` + `LogisticRegression`).
6. Build a full `ColumnTransformer` combining numeric and categorical preprocessing (`OneHotEncoder(handle_unknown="ignore")`) with `LogisticRegression`.
7. Compare against `DecisionTreeClassifier(max_depth=4, random_state=42)` using accuracy, precision, recall, and F1-score for class 1.
8. Save and reload the complete `Pipeline` using `joblib` and generate predictions on `Lab10_new_equipment_readings.csv`.

## Key Reflection Answers
- **Feature vs. Target:** Features (`X`) are input measurements used to make predictions; the target (`y`, `needs_inspection`) is the historical outcome being predicted.
- **Train/Test Split & Stratification:** Splitting evaluates generalization on unseen data. `stratify=y` preserves class proportions in both training and test sets.
- **Baseline Model:** A `most_frequent` dummy classifier gives a minimum benchmark to verify the ML model actually learns useful signal.
- **Precision vs. Recall:** Precision measures how many predicted positives are truly positive; recall measures how many actual positives the model caught. In maintenance, a **false negative** (missing a failing machine) is typically costlier than a false positive.
- **Why `Pipeline` & `ColumnTransformer`:** They apply numeric and categorical steps cleanly, prevent preprocessing data leakage before splitting, and guarantee identical transformations at inference time.
- **Why `handle_unknown="ignore"`:** Prevents crashes if new records contain an unseen `site` or `machine_type`.
- **Evaluation vs. Inference:** Evaluation scores predictions against known test labels; inference predicts labels for new unlabelled records (so no accuracy score can be computed).
- **Saving the Full Pipeline:** Saving preprocessing + model together ensures raw inputs undergo the exact fitted transformations, and should be accompanied by dependency versions and expected feature schema.

## AI Usage Log

### Tool Used
AI Assistant (Gemini)

### What I Asked
- Generate the complete AI-216 Lab 10 script (`lab10_ml_workflow.py`) covering Tasks 1–8 and documentation (`README.md`) packaged as a ZIP archive.

### What I Used
- End-to-end scikit-learn workflow script and reflection documentation.

### What I Verified or Changed Myself
- Syntax-checked `lab10_ml_workflow.py` cleanly before running locally with the supplied CSV datasets.
