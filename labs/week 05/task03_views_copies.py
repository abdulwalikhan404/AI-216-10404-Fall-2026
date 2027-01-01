"""Lab 05 - Task 3: Views, Copies & Accidental Mutation."""

import numpy as np

# Part A — A Slice View
print("=== Part A: Slice View ===")
readings = np.array([10, 20, 30, 40, 50])
slice_view = readings[:3]
slice_view[0] = 999
print("Slice view:", slice_view)
print("Original readings (mutated via view!):", readings)

# Part B — An Independent Copy
print("\n=== Part B: Independent Copy ===")
readings_fresh = np.array([10, 20, 30, 40, 50])
slice_copy = readings_fresh[:3].copy()
slice_copy[0] = 999
print("Slice copy:", slice_copy)
print("Original readings_fresh (unchanged):", readings_fresh)

# Part C — Two-Dimensional Arrays
print("\n=== Part C: 2D View vs Copy ===")
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
])
view_2d = matrix[:2, :2]
copy_2d = matrix[:2, :2].copy()

copy_2d[0, 0] = -100
print("After editing copy_2d, matrix[0, 0]:", matrix[0, 0])

view_2d[0, 0] = 777
print("After editing view_2d, matrix[0, 0]:", matrix[0, 0])
print("Matrix:\n", matrix)
