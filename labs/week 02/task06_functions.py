# Input: Sample numeric values, scores, lists, and thresholds passed to functions.
# Processing: Compute percentage, pass/fail status, and count of values >= threshold via return values.
# Output: Printed return values from each function call.

"""Lab 02 - Task 6: Refactor Logic into Functions."""


def calculate_percentage(obtained, total):
    """Return the percentage of obtained out of total (0 if total is 0)."""
    if total == 0:
        return 0
    return (obtained / total) * 100


def is_passing(score, passing_score):
    """Return True if score meets or exceeds passing_score, else False."""
    return score >= passing_score


def count_values_above_threshold(values, threshold):
    """Return the count of values that are greater than or equal to threshold."""
    count = 0
    for value in values:
        if value >= threshold:
            count += 1
    return count


if __name__ == "__main__":
    print(f"Percentage (423/500): {calculate_percentage(423, 500):.2f}%")
    print(f"is_passing(50, 50): {is_passing(50, 50)}")
    print(f"is_passing(49, 50): {is_passing(49, 50)}")
    sample_scores = [0.72, 0.81, 0.88, 0.91, 0.67, 0.86, 0.79]
    print(
        "Count >= 0.85:",
        count_values_above_threshold(sample_scores, 0.85),
    )
