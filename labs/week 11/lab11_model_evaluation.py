"""AI-216 Lab 11: Model Evaluation & Validation.

Covers Tasks 1-8 and the Optional Permutation Importance Challenge:
1. Dataset audit & target/feature separation (excluding record_id and target)
2. Error trade-off rationale + regression metric mini-exercise (MAE, RMSE, R^2)
3. Baseline DummyClassifier (strategy="most_frequent")
4. Leakage-safe preprocessing inside Pipeline + ColumnTransformer
5. Stratified 5-fold cross-validation comparing 4 candidates on identical folds
6. Underfitting / overfitting analysis (DecisionTree max_depth=[1, 3, None])
7. Feature engineering (temperature_vibration_interaction) & SelectKBest(k=5) inside CV
8. Final selection using CV recall, single evaluation on untouched test set,
   and post-evaluation permutation importance diagnostic.
"""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    balanced_accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    make_scorer,
    mean_absolute_error,
    mean_squared_error,
    precision_score,
    r2_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

DATA_PATH = Path(__file__).resolve().parent / "data" / "Lab11_equipment_inspections.csv"
TARGET = "needs_inspection"
ID_COLUMN = "record_id"
RANDOM_STATE = 42


def build_preprocessor(numeric_features: list[str], categorical_features: list[str]) -> ColumnTransformer:
    """Create a leakage-safe ColumnTransformer to be placed inside a Pipeline."""
    numeric_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])
    return ColumnTransformer(transformers=[
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features),
    ])


def summarize_cv_results(name: str, res: dict) -> dict:
    """Format mean +/- std for cross-validation metrics."""
    def fmt(key: str) -> str:
        vals = res[key]
        return f"{vals.mean():.3f} +/- {vals.std():.3f}"

    return {
        "Model": name,
        "Train Recall": f"{res['train_recall'].mean():.3f}",
        "Recall mean +/- std": fmt("test_recall"),
        "Precision mean +/- std": fmt("test_precision"),
        "F1 mean +/- std": fmt("test_f1"),
        "Balanced Acc mean +/- std": fmt("test_balanced_accuracy"),
        "ROC-AUC mean +/- std": fmt("test_roc_auc"),
        "_raw_recall": float(res["test_recall"].mean()),
    }


def run_regression_metric_exercise() -> None:
    """Task 2.2: Small regression metric exercise (MAE, RMSE, R^2)."""
    actual_hours = np.array([4, 8, 10, 14, 18], dtype=float)
    predicted_hours = np.array([5, 7, 13, 10, 20], dtype=float)

    mae = mean_absolute_error(actual_hours, predicted_hours)
    rmse = float(np.sqrt(mean_squared_error(actual_hours, predicted_hours)))
    r2 = r2_score(actual_hours, predicted_hours)

    print("\n=== Task 2.2: Regression Metrics Mini-Exercise ===")
    print(f"MAE:  {mae:.3f} hours")
    print(f"RMSE: {rmse:.3f} hours")
    print(f"R^2:  {r2:.3f}")


def main() -> None:
    run_regression_metric_exercise()

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found at {DATA_PATH}. "
            "Place Lab11_equipment_inspections.csv inside labs/week11/data/."
        )

    # Task 1 — Audit the Dataset
    data = pd.read_csv(DATA_PATH)
    print("\n=== Task 1: Dataset Audit ===")
    print("Shape:", data.shape)
    print("\nFirst 5 rows:")
    print(data.head())
    print("\nData types:")
    print(data.dtypes)
    print("\nMissing values per column:")
    print(data.isna().sum())
    print("\nTarget counts:")
    print(data[TARGET].value_counts().sort_index())
    print("\nTarget proportions (%):")
    print((data[TARGET].value_counts(normalize=True).sort_index() * 100).round(2))

    X = data.drop(columns=[TARGET, ID_COLUMN])
    y = data[TARGET]

    # Task 4.1 — Single final stratified 80/20 train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=RANDOM_STATE,
        stratify=y,
    )
    print("\n=== Task 4.1: Train / Test Split ===")
    print(f"Training set: {X_train.shape[0]} rows | class counts: {y_train.value_counts().sort_index().to_dict()}")
    print(f"Test set:     {X_test.shape[0]} rows | class counts: {y_test.value_counts().sort_index().to_dict()}")

    numeric_features = X_train.select_dtypes(include="number").columns.tolist()
    categorical_features = X_train.select_dtypes(include="object").columns.tolist()
    print("Numeric features:", numeric_features)
    print("Categorical features:", categorical_features)

    preprocessor = build_preprocessor(numeric_features, categorical_features)

    # Task 5 — Configure identical StratifiedKFold and scoring dict
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    scoring = {
        "recall": "recall",
        "precision": make_scorer(precision_score, zero_division=0),
        "f1": "f1",
        "balanced_accuracy": "balanced_accuracy",
        "roc_auc": "roc_auc",
    }

    candidate_models = {
        "Dummy baseline": Pipeline([
            ("preprocessor", preprocessor),
            ("classifier", DummyClassifier(strategy="most_frequent")),
        ]),
        "Logistic regression": Pipeline([
            ("preprocessor", preprocessor),
            ("classifier", LogisticRegression(max_iter=1000)),
        ]),
        "Decision tree (depth=3)": Pipeline([
            ("preprocessor", preprocessor),
            ("classifier", DecisionTreeClassifier(max_depth=3, random_state=RANDOM_STATE)),
        ]),
        "Random forest": Pipeline([
            ("preprocessor", preprocessor),
            ("classifier", RandomForestClassifier(n_estimators=200, min_samples_leaf=3, random_state=RANDOM_STATE)),
        ]),
    }

    print("\n=== Tasks 3 & 5: Stratified 5-Fold CV Model Comparison ===")
    cv_results = {}
    comparison_rows = []
    for name, workflow in candidate_models.items():
        res = cross_validate(
            workflow,
            X_train,
            y_train,
            cv=cv,
            scoring=scoring,
            return_train_score=True,
        )
        cv_results[name] = res
        comparison_rows.append(summarize_cv_results(name, res))

    comparison_df = pd.DataFrame(comparison_rows)
    display_cols = [c for c in comparison_df.columns if not c.startswith("_")]
    print(comparison_df[display_cols].to_string(index=False))

    # Task 6 — Underfitting & Overfitting (Decision Tree depth study)
    print("\n=== Task 6: Decision Tree Complexity Study ===")
    complexity_rows = []
    for depth in [1, 3, None]:
        tree_pipe = Pipeline([
            ("preprocessor", preprocessor),
            ("classifier", DecisionTreeClassifier(max_depth=depth, random_state=RANDOM_STATE)),
        ])
        res = cross_validate(tree_pipe, X_train, y_train, cv=cv, scoring=scoring, return_train_score=True)
        complexity_rows.append({
            "max_depth": str(depth),
            "Train Recall": f"{res['train_recall'].mean():.3f}",
            "CV Recall": f"{res['test_recall'].mean():.3f}",
            "Train F1": f"{res['train_f1'].mean():.3f}",
            "CV F1": f"{res['test_f1'].mean():.3f}",
            "Recall Gap": f"{(res['train_recall'].mean() - res['test_recall'].mean()):.3f}",
        })
    print(pd.DataFrame(complexity_rows).to_string(index=False))

    # Task 7A — Feature Engineering: temperature_vibration_interaction
    print("\n=== Task 7A: Feature Engineering Experiment ===")
    X_train_eng = X_train.copy()
    X_train_eng["temperature_vibration_interaction"] = (
        X_train_eng["temperature_c"] * X_train_eng["vibration_mm_s"]
    )
    eng_numeric = numeric_features + ["temperature_vibration_interaction"]
    eng_pipe = Pipeline([
        ("preprocessor", build_preprocessor(eng_numeric, categorical_features)),
        ("classifier", LogisticRegression(max_iter=1000)),
    ])
    eng_res = cross_validate(eng_pipe, X_train_eng, y_train, cv=cv, scoring=scoring, return_train_score=True)
    orig_lr_res = cv_results["Logistic regression"]
    print(f"Original LR -> Recall: {orig_lr_res['test_recall'].mean():.3f}, Precision: {orig_lr_res['test_precision'].mean():.3f}, F1: {orig_lr_res['test_f1'].mean():.3f}, ROC-AUC: {orig_lr_res['test_roc_auc'].mean():.3f}")
    print(f"Engineered LR -> Recall: {eng_res['test_recall'].mean():.3f}, Precision: {eng_res['test_precision'].mean():.3f}, F1: {eng_res['test_f1'].mean():.3f}, ROC-AUC: {eng_res['test_roc_auc'].mean():.3f}")

    # Task 7B — Feature Selection inside Pipeline: SelectKBest(f_classif, k=5)
    print("\n=== Task 7B: Feature Selection Experiment (SelectKBest k=5) ===")
    sel_pipe = Pipeline([
        ("preprocessor", preprocessor),
        ("selector", SelectKBest(score_func=f_classif, k=5)),
        ("classifier", LogisticRegression(max_iter=1000)),
    ])
    sel_res = cross_validate(sel_pipe, X_train, y_train, cv=cv, scoring=scoring, return_train_score=True)
    print(f"All features LR -> Recall: {orig_lr_res['test_recall'].mean():.3f}, Precision: {orig_lr_res['test_precision'].mean():.3f}, F1: {orig_lr_res['test_f1'].mean():.3f}")
    print(f"SelectKBest(5) LR -> Recall: {sel_res['test_recall'].mean():.3f}, Precision: {sel_res['test_precision'].mean():.3f}, F1: {sel_res['test_f1'].mean():.3f}")

    # Task 8 — Select winner by highest mean CV recall (primary metric)
    best_row = max(comparison_rows, key=lambda r: r["_raw_recall"])
    selected_name = best_row["Model"]
    selected_pipeline = candidate_models[selected_name]
    print(f"\n=== Task 8: Final Selection & Single Test Evaluation ===")
    print(f"Selected workflow (highest mean CV recall): {selected_name} (CV recall = {best_row['_raw_recall']:.3f})")

    selected_pipeline.fit(X_train, y_train)
    y_pred = selected_pipeline.predict(X_test)
    y_proba = selected_pipeline.predict_proba(X_test)[:, 1] if hasattr(selected_pipeline, "predict_proba") else None

    print("\nFinal Test Metrics:")
    print(f"Precision (class 1): {precision_score(y_test, y_pred, pos_label=1, zero_division=0):.3f}")
    print(f"Recall    (class 1): {recall_score(y_test, y_pred, pos_label=1, zero_division=0):.3f}")
    print(f"F1        (class 1): {f1_score(y_test, y_pred, pos_label=1, zero_division=0):.3f}")
    print(f"Balanced accuracy:   {balanced_accuracy_score(y_test, y_pred):.3f}")
    if y_proba is not None:
        print(f"ROC-AUC:             {roc_auc_score(y_test, y_proba):.3f}")
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, zero_division=0))

    # Optional Challenge — Permutation Feature Importance on untouched X_test (post-evaluation diagnostic)
    print("\n=== Optional: Permutation Feature Importance (F1, 10 repeats) ===")
    perm = permutation_importance(
        selected_pipeline,
        X_test,
        y_test,
        scoring="f1",
        n_repeats=10,
        random_state=RANDOM_STATE,
    )
    imp_df = (
        pd.DataFrame({
            "feature": X_test.columns,
            "importance_mean": perm.importances_mean,
            "importance_std": perm.importances_std,
        })
        .sort_values("importance_mean", ascending=False)
        .reset_index(drop=True)
    )
    print(imp_df.round(4).to_string(index=False))


if __name__ == "__main__":
    main()
