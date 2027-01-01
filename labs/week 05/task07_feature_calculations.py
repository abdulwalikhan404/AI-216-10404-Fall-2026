"""Lab 05 - Task 7: Feature Scaling & Numerical Model Calculations."""

import numpy as np

# Part A — Safe Min-Max Scaling (handling constant column)
feature_matrix = np.array([
    [10.0, 100.0, 5.0],
    [20.0, 150.0, 5.0],
    [30.0, 200.0, 5.0],
    [40.0, 250.0, 5.0],
])

col_min = feature_matrix.min(axis=0)
col_max = feature_matrix.max(axis=0)
col_span = col_max - col_min

safe_span = np.where(col_span == 0.0, 1.0, col_span)
scaled_matrix = np.where(
    col_span == 0.0,
    0.0,
    (feature_matrix - col_min) / safe_span,
)

print("=== Part A: Safe Min-Max Scaling ===")
print("Column minimums:", col_min)
print("Column maximums:", col_max)
print("Column spans:   ", col_span)
print("Scaled matrix:\n", scaled_matrix)
print("Shape preserved:", scaled_matrix.shape == feature_matrix.shape)
print("All finite?:    ", bool(np.isfinite(scaled_matrix).all()))
print("Note: Constant column (span == 0) is assigned 0.0 to avoid NaN/inf.")

# Part B — Simple Weighted Score
features = np.array([
    [1.0, 2.0],
    [2.0, 3.0],
    [3.0, 4.0],
])
weights = np.array([0.4, 0.6])
bias = 0.5

weighted_scores = features @ weights + bias
print("\n=== Part B: Weighted Score ===")
print("Weighted scores (features @ weights + bias):", weighted_scores)
print("Result shape:", weighted_scores.shape)
print("Note: features * weights is element-wise (shape (3, 2)), whereas @ computes dot product per sample (shape (3,)).")
