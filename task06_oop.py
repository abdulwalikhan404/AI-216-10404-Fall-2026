"""Lab 03 - Task 6: ScoreAnalyzer Class."""


class ScoreAnalyzer:
    """Stores a list of scores and provides cleaning and analysis methods."""

    def __init__(self, scores):
        self.scores = list(scores)

    def clean(self):
        """Keep only scores between 0 and 100 inclusive."""
        self.scores = [score for score in self.scores if 0 <= score <= 100]

    def average(self):
        """Return the average of self.scores, or None if empty."""
        if not self.scores:
            return None
        return sum(self.scores) / len(self.scores)

    def count_above(self, threshold):
        """Return the count of scores meeting or exceeding threshold."""
        return sum(1 for score in self.scores if score >= threshold)

    def summary(self):
        """Return a summary dictionary of the current scores."""
        if not self.scores:
            return {
                "count": 0,
                "average": None,
                "highest": None,
                "lowest": None,
            }
        return {
            "count": len(self.scores),
            "average": round(self.average(), 2),
            "highest": max(self.scores),
            "lowest": min(self.scores),
        }


if __name__ == "__main__":
    raw_scores = [78, -5, 110, 67, 90, 88]
    analyzer = ScoreAnalyzer(raw_scores)
    print("Before cleaning:", analyzer.scores)

    analyzer.clean()
    print("After cleaning:", analyzer.scores)
    print(f"Average: {analyzer.average():.2f}")
    print("Count >= 80:", analyzer.count_above(80))
    print("Summary:", analyzer.summary())

    empty_analyzer = ScoreAnalyzer([])
    print("\nEmpty summary:", empty_analyzer.summary())
