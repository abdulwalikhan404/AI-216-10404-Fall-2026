"""Lab 04 - Task 2: Aliasing vs Copying (Shallow & Deep Copy)."""

import copy

# Part A — Observe Aliasing
print("=== Part A: Aliasing ===")
aliased_original = [70, 80, 90]
aliased_processed = aliased_original
aliased_processed.append(100)
print("Original:", aliased_original)
print("Processed:", aliased_processed)

# Part B — Fix with Shallow Copy
print("\n=== Part B: Shallow Copy (.copy()) ===")
original_scores = [70, 80, 90]
processed_scores = original_scores.copy()
processed_scores.append(100)
print("Original:", original_scores)
print("Processed:", processed_scores)

# Part C — Shallow Copy vs Deep Copy on Nested Structures
print("\n=== Part C: Shallow vs Deep Copy ===")
raw_predictions = [
    {"id": 1, "label": "Spam"},
    {"id": 2, "label": "HAM"},
]
shallow_copy = raw_predictions.copy()
shallow_copy[0]["label"] = "spam"
print("Raw after shallow copy edit:", raw_predictions)

raw_predictions = [
    {"id": 1, "label": "Spam"},
    {"id": 2, "label": "HAM"},
]
deep_copy = copy.deepcopy(raw_predictions)
deep_copy[0]["label"] = "spam"
print("Raw after deep copy edit:", raw_predictions)
print("Deep copy:", deep_copy)
