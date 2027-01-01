"""Lab 03 - Task 5: Debugging Challenge (Corrected Version)."""


def calculate_average(scores):
    """Return the average of scores (None if empty)."""
    if not scores:
        return None
    total = 0
    for score in scores:
        # BUG 1 FIXED: was `total = score` (overwrote total instead of accumulating)
        total += score
    return total / len(scores)


def classify(average):
    """Classify the average score with proper condition ordering."""
    if average is None:
        return "No valid data"
    # BUG 2 FIXED: check >= 85 BEFORE >= 50 so high scores aren't caught early by >= 50
    if average >= 85:
        return "Excellent"
    elif average >= 50:
        return "Pass"
    else:
        return "Fail"


if __name__ == "__main__":
    scores = [60, 70, 80, 90]
    average = calculate_average(scores)
    print(f"Average: {average:.2f}")
    print("Result:", classify(average))

    # Additional check for Excellent
    high_scores = [85, 90, 95]
    high_avg = calculate_average(high_scores)
    print(f"\nAverage: {high_avg:.2f}")
    print("Result:", classify(high_avg))
