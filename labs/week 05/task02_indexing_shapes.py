"""Lab 05 - Task 2: Shapes, Reshaping, Indexing & Slicing."""

import numpy as np

# Each row = 1 observation; columns = [temperature_C, humidity_percent, vibration_score]
sensor_features = np.array([
    [20.0, 45.0, 0.30],
    [24.0, 52.0, 0.55],
    [27.0, 61.0, 0.70],
    [30.0, 72.0, 0.85],
])

# Part A — Inspect the Matrix
print("=== Part A: Matrix Info ===")
print("Shape:", sensor_features.shape, "(axis 0 = samples/observations, axis 1 = features)")
print("ndim:", sensor_features.ndim)
print("size:", sensor_features.size)
print("dtype:", sensor_features.dtype)

# Part B — Indexing and Slicing
print("\n=== Part B: Indexing & Slicing ===")
first_obs = sensor_features[0]
final_vibration = sensor_features[-1, 2]
temperatures_1d = sensor_features[:, 0]
humidity_2d = sensor_features[:, 1:2]
first_three_obs = sensor_features[:3, :]
last_two_features = sensor_features[:, 1:]

print("First observation:", first_obs, "| shape:", first_obs.shape)
print("Final observation vibration:", final_vibration)
print("Temperatures (1D):", temperatures_1d, "| shape:", temperatures_1d.shape)
print("Humidity (2D column):\n", humidity_2d, "| shape:", humidity_2d.shape)
print("First three observations:\n", first_three_obs, "| shape:", first_three_obs.shape)
print("Last two feature columns:\n", last_two_features, "| shape:", last_two_features.shape)

assert temperatures_1d.shape == (4,)
assert humidity_2d.shape == (4, 1)

# Part C — Reshaping
print("\n=== Part C: Reshaping ===")
values = np.arange(1, 13)
matrix_4x3 = values.reshape((4, 3))
print("Reshaped (4, 3):\n", matrix_4x3)

single_feature = np.array([10, 20, 30, 40])
single_feature_2d = single_feature.reshape((4, 1))
print("Single feature original shape:", single_feature.shape)
print("Single feature reshaped (4, 1):\n", single_feature_2d, "| shape:", single_feature_2d.shape)
