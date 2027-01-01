"""Lab 04 - Task 4: Dictionaries for Structured Records."""

model = {
    "name": "spam_classifier",
    "version": 2,
    "accuracy": 0.92,
    "threshold": 0.80,
    "status": "evaluated",
}

print("Model name:", model["name"])

model["accuracy"] = 0.94
model["owner"] = "AI-216 Team"

notes = model.get("notes", "No notes available")
print("Notes:", notes)

print("\nAll key-value pairs:")
for key, value in model.items():
    print(f"  {key}: {value}")

# Part B — Nested Dictionary
model["metrics"] = {
    "accuracy": 0.94,
    "precision": 0.91,
    "recall": 0.89,
}

print("\nNested metrics:")
print("Precision:", model["metrics"]["precision"])
print("Recall:", model["metrics"]["recall"])
