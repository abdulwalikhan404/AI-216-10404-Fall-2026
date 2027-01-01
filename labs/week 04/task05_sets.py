"""Lab 04 - Task 5: Sets for Unique Labels & Validation."""

training_labels = [
    "spam",
    "ham",
    "spam",
    "promotion",
    "ham",
]

test_labels = [
    "spam",
    "ham",
    "unknown",
    "promotion",
]

train_set = set(training_labels)
test_set = set(test_labels)

print("Unique training labels:", sorted(train_set))
print("In both:", sorted(train_set & test_set))
print("Only in test:", sorted(test_set - train_set))
print("In either:", sorted(train_set | test_set))
