"""Lab 04 - Task 8: Data Structure Selection Examples."""

# Scenario A: Ordered model evaluation history -> list
evaluated_models = ["baseline_logreg", "linear_svc", "random_forest", "vit_small"]

# Scenario B: Fixed image dimensions -> tuple
fixed_image_size = (224, 224)

# Scenario C: Model configuration with named fields -> dictionary
model_config = {
    "model_name": "spam_classifier",
    "threshold": 0.80,
    "version": 2,
    "debug": False,
}

# Scenario D: Unique class labels -> set
unique_labels = {"spam", "ham", "promotion"}

# Scenario E: Collection of structured prediction records -> list of dictionaries
prediction_records = [
    {"id": 1, "label": "spam", "confidence": 0.94},
    {"id": 2, "label": "ham", "confidence": 0.72},
]

# Scenario F: Allowed vs external labels -> sets
allowed_labels = {"spam", "ham", "promotion"}
external_labels = {"spam", "unknown"}
unexpected_labels = external_labels - allowed_labels

print("Scenario A (list):", evaluated_models)
print("Scenario B (tuple):", fixed_image_size)
print("Scenario C (dict):", model_config)
print("Scenario D (set):", sorted(unique_labels))
print("Scenario E (list of dicts):", prediction_records)
print("Scenario F (unexpected via set diff):", sorted(unexpected_labels))
