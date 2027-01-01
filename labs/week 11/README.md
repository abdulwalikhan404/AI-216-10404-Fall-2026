# Lab 11 — Model Evaluation & Validation

## Student Information
- **Name:** Abdul Wali Khan
- **Student ID:** 10404
- **Semester:** 3rd Semester, BS Artificial Intelligence (BSAI)

## How to Run
Place `Lab11_equipment_inspections.csv` inside `labs/week11/data/`, then run from the repository root:
```bash
python labs/week11/lab11_model_evaluation.py
```

## Prediction Problem
- **Target:** `needs_inspection` (`0` = no inspection needed, `1` = inspection needed)
- **Positive class:** `1`
- **False positive:** Predicts inspection needed (`1`), actual label is `0` (unnecessary inspection).
- **False negative:** Predicts no inspection (`0`), actual label is `1` (missed equipment issue).
- **Primary metric:** Recall for class 1 (under the lab assumption that false negatives are costlier than false positives), with precision, F1, balanced accuracy, ROC-AUC, and confusion matrix as supporting evidence.

## Regression Metric Mini-Exercise (Task 2.2)
For `actual_hours = [4, 8, 10, 14, 18]` and `predicted_hours = [5, 7, 13, 10, 20]`:
- **MAE:** `2.200` hours (average absolute error)
- **RMSE:** `2.608` hours (penalizes larger errors more heavily due to squaring)
- **R²:** `0.715`
- Classification metrics (accuracy, precision, recall) are unsuitable for continuous repair-duration targets.

## Methodology Highlights
- Excluded `record_id` and `needs_inspection` from `X`.
- Single final stratified 80/20 split (`192` train / `48` test, `random_state=42`).
- All learned preprocessing (`SimpleImputer`, `StandardScaler`, `OneHotEncoder(handle_unknown="ignore")`) and `SelectKBest(k=5)` are placed **inside** `Pipeline` / `ColumnTransformer` to prevent data leakage across folds.
- All candidate models (`DummyClassifier`, `LogisticRegression`, `DecisionTreeClassifier`, `RandomForestClassifier`) are evaluated on the exact same 5-fold `StratifiedKFold` splits.
- Final winner is selected automatically using highest mean CV recall, then evaluated **once** on the untouched test set, followed by optional `permutation_importance` diagnostic.

## Limitations
- Synthetic teaching dataset (240 rows); not evidence of real-world safety/maintenance accuracy.
- No machine-group ID or timestamp, so random stratified folds cannot test generalization to unseen machines or future time periods.

## AI Usage Log
- **Tool used:** AI Assistant (Gemini)
- **What I asked:** Generate the complete AI-216 Lab 11 script (`lab11_model_evaluation.py`) and `README.md` packaged as a ZIP archive.
- **What I used:** Full evaluation, cross-validation, complexity, feature-engineering, feature-selection, and permutation-importance script plus documentation template.
- **What I verified or changed myself:** Syntax-checked `lab11_model_evaluation.py` and verified the regression metric mini-exercise outputs.
