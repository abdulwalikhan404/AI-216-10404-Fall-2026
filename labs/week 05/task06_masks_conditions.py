"""Lab 05 - Task 6: Boolean Masks, Validation & np.where()."""

import numpy as np

REVIEW_THRESHOLD = 0.80

confidence_scores = np.array([0.94, 0.79, -0.10, 0.88, 1.20, 0.63, 0.81])

# Part A — Validate
valid_mask = (confidence_scores >= 0.0) & (confidence_scores <= 1.0)
valid_scores = confidence_scores[valid_mask]
invalid_count = int(np.sum(~valid_mask))
valid_count = int(np.sum(valid_mask))

print("=== Part A: Validation ===")
print("Scores:", confidence_scores)
print("Valid mask:", valid_mask)
print("Valid scores:", valid_scores)
print("Invalid count:", invalid_count)
print("Valid count:", valid_count)

# Part B — Review Flags (only on valid scores)
labels = np.where(valid_scores < REVIEW_THRESHOLD, "review", "accepted")
print("\n=== Part B: Review Flags ===")
print("Labels:", labels)

# Part C — Summary
accepted_count = int(np.sum(labels == "accepted"))
review_count = int(np.sum(labels == "review"))
accepted_share = (accepted_count / valid_count) * 100.0 if valid_count > 0 else 0.0

print("\n=== Part C: Summary ===")
print(f"Mean valid confidence: {valid_scores.mean():.4f}")
print(f"Accepted count: {accepted_count}")
print(f"Review count: {review_count}")
print(f"Share marked accepted: {accepted_share:.2f}%")

# Required Boundary Checks
print("\n=== Boundary Checks ===")
boundary_values = np.array([-0.01, 0.0, 0.799, 0.80, 1.0, 1.01])
b_valid_mask = (boundary_values >= 0.0) & (boundary_values <= 1.0)
b_valid = boundary_values[b_valid_mask]
b_labels = np.where(b_valid < REVIEW_THRESHOLD, "review", "accepted")
print("Boundary inputs:", boundary_values)
print("Valid mask:     ", b_valid_mask)
print("Valid labels:   ", b_labels)
