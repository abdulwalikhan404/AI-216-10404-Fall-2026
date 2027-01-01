"""Lab 05 - Optional Challenge: Python Loop vs NumPy Vectorization Benchmark."""

import time
import numpy as np

values_list = list(range(200_000))
values_array = np.array(values_list, dtype=float)

# Note: Array creation time is NOT included in the transformation timing below.
start = time.perf_counter()
list_result = [v * 2 for v in values_list]
list_time = time.perf_counter() - start

start = time.perf_counter()
np_result = values_array * 2
np_time = time.perf_counter() - start

print(f"List comprehension time: {list_time * 1000:.3f} ms")
print(f"NumPy vectorized time:   {np_time * 1000:.3f} ms")
print("Equivalent results?:", np.allclose(list_result, np_result))
if np_time > 0:
    print(f"Speedup (NumPy vs list): {list_time / np_time:.2f}x")
