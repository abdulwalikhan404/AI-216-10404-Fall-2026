"""Lab 05 - Task 5: Broadcasting, Aggregations & the Meaning of axis."""

import numpy as np

features = np.array([
    [10.0, 100.0, 1.0],
    [20.0, 200.0, 2.0],
    [30.0, 300.0, 3.0],
    [40.0, 400.0, 4.0],
])

# Part A — Aggregation
print("=== Part A: Aggregations ===")
overall_mean = features.mean()
col_means = features.mean(axis=0)
row_means = features.mean(axis=1)
col_mins = features.min(axis=0)
col_maxs = features.max(axis=0)

print(f"Overall mean: {overall_mean:.2f} | shape: {np.shape(overall_mean)}")
print(f"Column means (axis=0): {col_means} | shape: {col_means.shape}")
print(f"Row means    (axis=1): {row_means} | shape: {row_means.shape}")
print(f"Column mins  (axis=0): {col_mins} | shape: {col_mins.shape}")
print(f"Column maxs  (axis=0): {col_maxs} | shape: {col_maxs.shape}")

# Part B — Broadcasting
print("\n=== Part B: Broadcasting ===")
centered = features - col_means
print("Centered shape:", centered.shape)
print("Centered column means (approx 0):", centered.mean(axis=0))
assert np.allclose(centered.mean(axis=0), 0.0)

factors = np.array([1.0, 0.01, 10.0])  # shape (3,) broadcasts across 4 rows
scaled_by_factors = features * factors
print("Scaled by factors [1.0, 0.01, 10.0]:\n", scaled_by_factors)

# Part C — Incompatible Shape vs Reshaping
print("\n=== Part C: Shape Compatibility ===")
row_offsets = np.array([1.0, 2.0, 3.0, 4.0])  # shape (4,)
try:
    _ = features + row_offsets
except ValueError as err:
    print("Direct features + row_offsets (4,3)+(4,) raised ValueError:", err)

row_offsets_col = row_offsets.reshape((4, 1))
with_offsets = features + row_offsets_col
print("After reshape to (4, 1), result shape:", with_offsets.shape)
print("Result:\n", with_offsets)
