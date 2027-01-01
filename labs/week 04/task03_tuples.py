"""Lab 04 - Task 3: Tuples for Fixed Data."""


def summarize_scores(scores):
    """Return (minimum, maximum, average) as a tuple, or None if empty."""
    if not scores:
        return None
    return (min(scores), max(scores), sum(scores) / len(scores))


if __name__ == "__main__":
    # Part A — Unpacking Fixed Data
    image_size = (224, 224)
    model_result = ("baseline_cnn", 0.91)

    width, height = image_size
    model_name, accuracy = model_result
    print(f"Image size: {width} x {height}")
    print(f"Model: {model_name} | Accuracy: {accuracy}")

    # Part B — Returning a Tuple
    sample_summary = summarize_scores([72, 88, 91, 67])
    if sample_summary is not None:
        minimum, maximum, average = sample_summary
        print(f"Minimum: {minimum} | Maximum: {maximum} | Average: {average}")

    empty_summary = summarize_scores([])
    print("Empty:", empty_summary)

    # Part C — Tuples as Dictionary Keys
    input_models = {
        (224, 224): "resnet50",
        (299, 299): "inception_v3",
        (384, 384): "vit_base",
    }
    print("Model for 299x299:", input_models[(299, 299)])

    try:
        bad_dict = {[224, 224]: "resnet50"}
    except TypeError as error:
        print(f"TypeError: {error}")
