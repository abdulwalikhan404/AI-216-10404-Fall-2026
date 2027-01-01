"""Lab 04 - Task 6: List, Dictionary, and Set Comprehensions."""

# Part A — List Comprehension
raw_scores = [78, -5, 92, 110, 67, 85]
valid_scores = [score for score in raw_scores if 0 <= score <= 100]
normalized_scores = [score / 100 for score in valid_scores]

# Part B — Dictionary Comprehension
student_scores = {
    "Ali": 72,
    "Sara": 91,
    "Ahmed": 45,
    "Fatima": 88,
}
PASSING_SCORE = 50
pass_status = {name: (score >= PASSING_SCORE) for name, score in student_scores.items()}

# Part C — Set Comprehension
labels = ["Spam", "HAM", "spam", "Ham", "UNKNOWN"]
normalized_labels = {label.strip().lower() for label in labels}

print("Valid:", valid_scores)
print("Normalized:", normalized_scores)
print("Pass status:", pass_status)
print("Labels:", sorted(normalized_labels))
