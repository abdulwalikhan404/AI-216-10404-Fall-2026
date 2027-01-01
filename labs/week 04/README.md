# Lab 04 — Python Data Structures & Clean Code

## Student Information
- **Name:** Abdul Wali Khan
- **Student ID:** 10404
- **Semester:** 3rd Semester, BS Artificial Intelligence (BSAI)

## Concepts Practiced
- Lists (`append`, `extend`, `index`, slicing, `sorted`)
- Aliasing, shallow copy (`.copy()`), and deep copy (`copy.deepcopy`)
- Tuples, unpacking, multiple return values, and hashability (dictionary keys)
- Dictionaries, `.get()`, `.items()`, and nested dictionaries
- Sets, uniqueness, union (`|`), intersection (`&`), and difference (`-`)
- List, dictionary, and set comprehensions
- `enumerate()` and `zip()`
- Data structure selection and modeling
- Clean-code refactoring and handling incomplete/inconsistent records

## Tasks Completed
1. `task01_lists.py` — List operations and non-destructive sorting
2. `task02_copying.py` — Aliasing, shallow copy, and deep copy
3. `task03_tuples.py` — Tuples, unpacking, empty-list check, and dict keys
4. `task04_dictionaries.py` — Structured metadata and nested metrics
5. `task05_sets.py` — Set operations and label validation
6. `task06_comprehensions.py` — List, dictionary, and set comprehensions
7. `task07_iteration_tools.py` — `enumerate()` and `zip()`
8. `task08_data_modeling.py` — Data structure selection implementations
9. `task09_clean_code/` — Modular prediction analysis (Part A refactor + Part B extension)
10. `optional_label_report.py` — Per-label confidence report (`dict`, `defaultdict`, `Counter`)

## Aliasing vs Copying (Task 2)
- **Why both variables changed in Part A:** `processed_scores = original_scores` created an alias pointing to the exact same list object in memory, not two separate lists.
- **Why `.copy()` failed in Part C:** `.copy()` performs a shallow copy—it creates a new outer list, but the inner dictionaries are still shared references. Modifying `shallow_copy[0]["label"]` also mutated `raw_predictions[0]["label"]`. `copy.deepcopy()` recursively copies nested objects so the raw data stays protected.

## Hashability (Task 3 Part C)
- A **tuple** of immutable elements is immutable, so its hash value never changes—making it valid as a dictionary key.
- A **list** is mutable, so its hash could change after insertion, which would break dictionary lookup. Python prevents this with `TypeError: unhashable type: 'list'`.

## Sets vs Lists for Validation (Task 5)
- **Clarity:** Set operators (`|`, `&`, `-`) express validation intent directly (e.g., `test_set - train_set` immediately shows unexpected labels).
- **Speed:** Set membership checks (`x in set`) use hash tables ($O(1)$ average time), whereas list lookups scan linearly ($O(n)$).

## Data Structure Decisions (Task 8)
- **Scenario A (`list`):** Preserves exact evaluation order.
- **Scenario B (`tuple`):** Fixed, immutable `(width, height)` pair.
- **Scenario C (`dict`):** Maps meaningful field names to configuration values.
- **Scenario D (`set`):** Guarantees unique class labels.
- **Scenario E (`list` of `dict`):** Ordered collection of structured prediction records.
- **Scenario F (`set`):** Fast comparison and difference between allowed and external labels.

## Clean-Code Refactoring (Task 9)
- **What was wrong in the original code:** Single-letter names (`x`, `y`, `z`, `d`), magic value `0.8`, and mixed responsibilities made it hard to read and maintain.
- **How behavior was verified:** Refactored output matched the original (`Selected IDs: [1, 4, 5, 6]`, `Label counts: {'spam': 2, 'ham': 3, 'promotion': 2}`).
- **Handling incomplete records:** `split_complete_records()` skips records missing required fields and reports their IDs (`[9]`) rather than silently dropping data.
- **Optional Challenge (`defaultdict`):** `defaultdict(list)` avoids manually checking `if label not in groups: groups[label] = []`, making grouping code shorter and clearer.

## AI Usage Log

### Tool Used
AI Assistant (Gemini)

### What I Asked
- Generate the complete Week 4 lab structure (`labs/week04/`), Python scripts for Tasks 1–9 and the optional challenge, and `README.md` packaged as a ZIP archive.

### What I Used
- All scripts, refactored modules inside `task09_clean_code/`, and `README.md` documentation.

### What I Verified or Changed Myself
- Executed and verified outputs for every script and `task09_clean_code/main.py`.
