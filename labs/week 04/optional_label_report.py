"""Lab 04 - Optional Challenge: Per-Label Confidence Report."""

from collections import Counter, defaultdict

CLEANED_RECORDS = [
    {"id": 1, "label": "spam", "confidence": 0.94},
    {"id": 2, "label": "ham", "confidence": 0.72},
    {"id": 3, "label": "promotion", "confidence": 0.41},
    {"id": 4, "label": "spam", "confidence": 0.89},
    {"id": 5, "label": "ham", "confidence": 0.97},
    {"id": 6, "label": "promotion", "confidence": 0.83},
    {"id": 7, "label": "ham", "confidence": 0.58},
    {"id": 8, "label": "spam", "confidence": 0.91},
    {"id": 10, "label": "unknown", "confidence": 0.86},
    {"id": 11, "label": "ham", "confidence": 0.66},
]


def group_plain_dict(records):
    """Group confidence scores by label using a plain dictionary."""
    groups = {}
    for record in records:
        label = record["label"]
        if label not in groups:
            groups[label] = []
        groups[label].append(record["confidence"])
    return groups


def group_defaultdict(records):
    """Group confidence scores by label using collections.defaultdict(list)."""
    groups = defaultdict(list)
    for record in records:
        groups[record["label"]].append(record["confidence"])
    return groups


def print_report(title, groups):
    print(f"=== {title} ===")
    print(f"{'label':<11}{'count':>6}{'avg_conf':>10}{'max_conf':>10}")
    for label in sorted(groups):
        scores = groups[label]
        avg_conf = sum(scores) / len(scores)
        max_conf = max(scores)
        print(f"{label:<11}{len(scores):>6}{avg_conf:>10.3f}{max_conf:>10.2f}")


if __name__ == "__main__":
    print_report("Plain Dictionary", group_plain_dict(CLEANED_RECORDS))
    print()
    print_report("collections.defaultdict(list)", group_defaultdict(CLEANED_RECORDS))

    label_counts = Counter(r["label"] for r in CLEANED_RECORDS)
    most_common_label, most_common_count = label_counts.most_common(1)[0]
    print(f"\nMost common label: {most_common_label} ({most_common_count})")
