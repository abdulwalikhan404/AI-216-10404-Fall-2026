"""Lab 03 - Task 1: Function Design & Reuse."""


def calculate_average(scores):
    """Return the average of scores, or None if the list is empty."""
    if not scores:
        return None
    return sum(scores) / len(scores)


def find_highest(scores):
    """Return the highest value in scores, or None if the list is empty."""
    if not scores:
        return None
    return max(scores)


def count_above_threshold(scores, threshold):
    """Return how many scores are greater than or equal to threshold."""
    count = 0
    for score in scores:
        if score >= threshold:
            count += 1
    return count


def classify_average(average):
    """Classify an average score into a performance category."""
    if average is None:
        return "No valid data"
    if average >= 85:
        return "Excellent"
    elif average >= 70:
        return "Good"
    elif average >= 50:
        return "Satisfactory"
    else:
        return "Needs Improvement"


if __name__ == "__main__":
    scores = [78, 85, 92, 67, 88]
    threshold = 80

    avg = calculate_average(scores)
    highest = find_highest(scores)
    above_count = count_above_threshold(scores, threshold)
    classification = classify_average(avg)

    print("=== Assessment Score Summary ===")
    print(f"Scores: {scores}")
    print(f"Average: {avg:.2f}")
    print(f"Highest Score: {highest}")
    print(f"Scores >= {threshold}: {above_count}")
    print(f"Classification: {classification}")

    print("\n=== Empty List Edge Case ===")
    empty_avg = calculate_average([])
    print(f"Average: {empty_avg}")
    print(f"Highest: {find_highest([])}")
    print(f"Classification: {classify_average(empty_avg)}")
