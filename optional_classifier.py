"""Lab 03 - Optional Challenge: Mini ML-Like ThresholdClassifier."""


class ThresholdClassifier:
    """Simple binary classifier based on a numeric threshold."""

    def __init__(self, threshold=60):
        self.threshold = threshold

    def predict_one(self, value):
        """Predict True if value >= threshold, else False."""
        return value >= self.threshold

    def predict(self, values):
        """Return a list of boolean predictions for all input values."""
        return [self.predict_one(v) for v in values]

    def accuracy(self, values, true_labels):
        """Return classification accuracy; raise ValueError on length mismatch."""
        if len(values) != len(true_labels):
            raise ValueError("values and true_labels must have the same length.")
        if not values:
            return 0.0
        predictions = self.predict(values)
        correct = sum(
            1 for pred, actual in zip(predictions, true_labels) if pred == actual
        )
        return correct / len(values)


if __name__ == "__main__":
    model = ThresholdClassifier(threshold=60)
    values = [45, 70, 80, 30]
    labels = [False, True, True, False]

    print("Predictions:", model.predict(values))
    print(f"Accuracy: {model.accuracy(values, labels):.2f}")
