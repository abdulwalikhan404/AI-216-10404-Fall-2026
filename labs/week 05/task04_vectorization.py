"""Lab 05 - Task 4: Vectorization & Numerical Data Types."""

import numpy as np

# Part A — Convert Temperatures Without a Python Loop
print("=== Part A: Temperature Conversion ===")
temperatures_c = [0.0, 10.0, 22.5, 30.0, 40.0]

# Loop version
fahrenheit_loop = [(c * 9 / 5) + 32 for c in temperatures_c]

# Vectorized NumPy version
temps_c_arr = np.array(temperatures_c, dtype=float)
fahrenheit_np = (temps_c_arr * 9 / 5) + 32

print("Loop result:      ", fahrenheit_loop)
print("NumPy result:     ", fahrenheit_np)
print("Equivalent (allclose)?", np.allclose(fahrenheit_loop, fahrenheit_np))

# Part B — Element-Wise Operations
print("\n=== Part B: Element-Wise Score Adjustments ===")
base_scores = np.array([0.70, 0.82, 0.91, 0.77])
score_adjustments = np.array([0.03, -0.02, 0.01, 0.05])
adjusted_scores = base_scores + score_adjustments

print("Adjusted scores:", adjusted_scores)
print(f"Min: {adjusted_scores.min():.2f}")
print(f"Max: {adjusted_scores.max():.2f}")
print(f"Average: {adjusted_scores.mean():.4f}")

# Part C — dtype Matters
print("\n=== Part C: Pixel Normalization & dtype ===")
pixels = np.array([0, 64, 128, 255], dtype=np.uint8)
print("Original pixels:", pixels, "| dtype:", pixels.dtype)

pixels_scaled = pixels.astype(np.float64) / 255.0
print("Scaled pixels:  ", np.round(pixels_scaled, 4), "| dtype:", pixels_scaled.dtype)
