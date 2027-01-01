# Input: A list of model scores and a target threshold.
# Processing: Count scores meeting/exceeding vs below threshold; compute average and percentage.
# Output: Summary counts, average score, and percentage meeting target (2 decimal places).

"""Lab 02 - Task 4: Model Score Analysis."""

# Why might this logic later be placed inside a reusable function?
# Placing this inside a function lets us evaluate different models, datasets,
# and thresholds without duplicating code, making testing and maintenance easier.

scores = [0.72, 0.81, 0.88, 0.91, 0.67, 0.86, 0.79]
threshold = 0.85

if len(scores) == 0:
    print("No scores provided. Cannot perform analysis.")
else:
    meeting_target = 0
    below_target = 0
    total_score = 0.0

    for score in scores:
        total_score += score
        if score >= threshold:
            meeting_target += 1
        else:
            below_target += 1

    average_score = total_score / len(scores)
    percentage_meeting = (meeting_target / len(scores)) * 100

    print(f"Meeting target (>= {threshold:.2f}): {meeting_target}")
    print(f"Below target: {below_target}")
    print(f"Average score: {average_score:.2f}")
    print(f"Percentage meeting target: {percentage_meeting:.2f}%")
