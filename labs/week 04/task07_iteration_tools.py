"""Lab 04 - Task 7: enumerate() & zip()."""

# Part A — enumerate()
experiments = [0.81, 0.86, 0.79, 0.91]
print("=== Part A: Experiment Results ===")
for idx, score in enumerate(experiments, start=1):
    print(f"Experiment {idx}: {score}")

# Part B — zip()
predictions = [True, False, True, True]
actual = [True, False, False, True]

print("\n=== Part B: Prediction Comparison ===")
correct_count = 0
for pred, act in zip(predictions, actual):
    is_correct = pred == act
    if is_correct:
        correct_count += 1
    print(f"Predicted: {pred} | Actual: {act} | Correct: {is_correct}")

accuracy = correct_count / len(predictions) if predictions else 0.0
print(f"Accuracy: {accuracy:.2f}")
