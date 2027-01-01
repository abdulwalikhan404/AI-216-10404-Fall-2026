"""Lab 06 - Task 1: From Python Collections to Pandas."""

import pandas as pd

# Part A — Create a Series
model_names = ["baseline", "decision_tree", "linear"]
accuracy_values = [0.79, 0.87, 0.84]

accuracy_series = pd.Series(accuracy_values, index=model_names, name="accuracy")

print("=== Part A: Pandas Series ===")
print(accuracy_series)
print("Decision tree accuracy:", accuracy_series["decision_tree"])
print(f"Mean accuracy: {accuracy_series.mean():.4f}")
print("Index:", accuracy_series.index.tolist())
print("Dtype:", accuracy_series.dtype)

# Part B — Create a DataFrame
experiments = [
    {"model": "baseline", "accuracy": 0.79, "latency_ms": 55},
    {"model": "decision_tree", "accuracy": 0.87, "latency_ms": 120},
    {"model": "linear", "accuracy": 0.84, "latency_ms": 68},
]

experiments_df = pd.DataFrame(experiments)

print("\n=== Part B: Pandas DataFrame ===")
print(experiments_df)
print("Shape:", experiments_df.shape)
print("Columns:", experiments_df.columns.tolist())

acc_col_series = experiments_df["accuracy"]
acc_col_df = experiments_df[["accuracy"]]

print("\nSelection df['accuracy'] type:", type(acc_col_series))
print("Selection df[['accuracy']] type:", type(acc_col_df))
