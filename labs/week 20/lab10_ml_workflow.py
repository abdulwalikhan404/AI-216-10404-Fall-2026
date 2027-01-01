"""AI-216 Lab 10: Machine Learning Workflows with scikit-learn.

Covers Tasks 1-8:
1. Feature/target separation
2. Stratified 80/20 train/test split
3. Baseline DummyClassifier (most_frequent)
4. Numeric-only LogisticRegression pipeline
5. Full ColumnTransformer (numeric + categorical) LogisticRegression pipeline
6. DecisionTreeClassifier comparison & metrics table
7. Inference on new unlabelled equipment readings
8. Saving and reloading the complete pipeline with joblib
"""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "Lab10_equipment_inspections.csv"
NEW_DATA_PATH = BASE_DIR / "Lab10_new_equipment_readings.csv"
MODEL_OUT_PATH = BASE_DIR / "equipment_inspection_pipeline.joblib"

NUMERIC_FEATURES = [
    "temperature_c",
    "vibration_mm_s",
    "runtime_hours",
    "days_since_service",
]
CATEGORICAL_FEATURES = [
    "site",
    "machine_type",
]


def evaluate_model(name: str, y_true, y_pred) -> dict:
    """Compute and print evaluation metrics, returning a summary row."""
    acc = accuracy_score(y_true, y_pred)
    prec = precision_score(y_true, y_pred, pos_label=1, zero_division=0)
    rec = recall_score(y_true, y_pred, pos_label=1, zero_division=0)
    f1 = f1_score(y_true, y_pred, pos_label=1, zero_division=0)

    print(f"\n--- {name} ---")
    print(f"Accuracy: {acc:.4f}")
    print("Confusion matrix:")
    print(confusion_matrix(y_true, y_pred))
    print("Classification report:")
    print(classification_report(y_true, y_pred, zero_division=0))

    return {
        "Model": name,
        "Accuracy": round(acc, 4),
        "Precision (class 1)": round(prec, 4),
        "Recall (class 1)": round(rec, 4),
        "F1-score (class 1)": round(f1, 4),
    }


def main() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Missing dataset: {DATA_PATH}. Place Lab10_equipment_inspections.csv in {BASE_DIR}."
        )

    # 4. Understand the dataset
    df = pd.read_csv(DATA_PATH)
    print("=== Dataset Inspection ===")
    print(df.head())
    print("Shape:", df.shape)
    print("Missing values:\n", df.isna().sum())
    print("Target distribution:\n", df["needs_inspection"].value_counts())

    # Task 1 — Define features (X) and target (y)
    X = df.drop(columns=["needs_inspection", "record_id"])
    y = df["needs_inspection"]
    print("\n=== Task 1: Features & Target ===")
    print("Feature shape:", X.shape)
    print("Target shape:", y.shape)
    print("Features:", X.columns.tolist())

    # Task 2 — Stratified 80/20 train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )
    print("\n=== Task 2: Train/Test Split ===")
    print("Training features:", X_train.shape)
    print("Test features:", X_test.shape)
    print("Training target distribution:\n", y_train.value_counts(normalize=True))
    print("Test target distribution:\n", y_test.value_counts(normalize=True))

    comparison_rows = []

    # Task 3 — Baseline model
    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(X_train, y_train)
    baseline_preds = baseline.predict(X_test)
    comparison_rows.append(evaluate_model("Baseline (most_frequent)", y_test, baseline_preds))

    # Task 4 — First classifier (numeric features only)
    numeric_pipeline = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("model", LogisticRegression(max_iter=1000)),
    ])
    numeric_pipeline.fit(X_train[NUMERIC_FEATURES], y_train)
    numeric_preds = numeric_pipeline.predict(X_test[NUMERIC_FEATURES])
    evaluate_model("Logistic Regression (numeric only)", y_test, numeric_preds)

    # Task 5 — Full preprocessor (numeric + categorical) + LogisticRegression
    numeric_preprocessor = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])
    categorical_preprocessor = Pipeline(steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])
    preprocessor = ColumnTransformer(transformers=[
        ("numeric", numeric_preprocessor, NUMERIC_FEATURES),
        ("categorical", categorical_preprocessor, CATEGORICAL_FEATURES),
    ])

    model_pipeline = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(max_iter=1000)),
    ])
    model_pipeline.fit(X_train, y_train)
    logreg_preds = model_pipeline.predict(X_test)
    comparison_rows.append(evaluate_model("Logistic Regression (full)", y_test, logreg_preds))

    # Task 6 — Decision Tree comparison
    tree_pipeline = Pipeline(steps=[
        ("preprocessor", preprocessor),
        ("classifier", DecisionTreeClassifier(max_depth=4, random_state=42)),
    ])
    tree_pipeline.fit(X_train, y_train)
    tree_preds = tree_pipeline.predict(X_test)
    comparison_rows.append(evaluate_model("Decision Tree (max_depth=4)", y_test, tree_preds))

    print("\n=== Task 6: Model Comparison Table ===")
    comparison_df = pd.DataFrame(comparison_rows)
    print(comparison_df.to_string(index=False))

    # Task 8 — Save & reload full pipeline
    joblib.dump(model_pipeline, MODEL_OUT_PATH)
    loaded_pipeline = joblib.load(MODEL_OUT_PATH)
    print(f"\n=== Task 8: Saved & Reloaded Pipeline ===\nPath: {MODEL_OUT_PATH}")

    # Task 7 — Predict on new unlabelled equipment records
    if NEW_DATA_PATH.exists():
        new_data = pd.read_csv(NEW_DATA_PATH)
        print("\n=== Task 7: New Equipment Predictions ===")
        print(new_data.head())
        print("Missing values:\n", new_data.isna().sum())

        new_X = new_data.drop(columns=["record_id"])
        new_preds = loaded_pipeline.predict(new_X)

        results = new_data[["record_id"]].copy()
        results["predicted_needs_inspection"] = new_preds
        print("\nPredictions (model-generated, not verified maintenance decisions):")
        print(results.to_string(index=False))
    else:
        print(f"\nNote: Place {NEW_DATA_PATH.name} in {BASE_DIR} to run Task 7 inference.")


if __name__ == "__main__":
    main()
