"""Lab 05 - Task 1: From Python Lists to NumPy Arrays."""

import numpy as np

# Part A — List Versus Array
scores_list = [65, 75, 85, 95]
scores_array = np.array(scores_list)

print("=== Part A: List vs Array ===")
print("List + List (concatenation):", scores_list + scores_list)
print("Array + Array (element-wise):", scores_array + scores_array)

# Add 5 to every score without a loop
scores_plus_five = scores_array + 5
print("Array + 5 (vectorized):", scores_plus_five)

# Part B — Array Information
print("\n=== Part B: Array Information ===")
print("Values:", scores_array)
print("Python type:", type(scores_array))
print("Shape:", scores_array.shape)
print("Dimensions (ndim):", scores_array.ndim)
print("Size:", scores_array.size)
print("Dtype:", scores_array.dtype)

# Part C — Creating Arrays
print("\n=== Part C: Creating Arrays ===")
zeros_arr = np.zeros(5)
ones_arr = np.ones(5)
evens_arr = np.arange(2, 11, 2)
linspace_arr = np.linspace(0, 1, 5)

print("np.zeros(5):", zeros_arr)
print("np.ones(5):", ones_arr)
print("np.arange(2, 11, 2):", evens_arr)
print("np.linspace(0, 1, 5):", linspace_arr)
