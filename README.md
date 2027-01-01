# Lab 03 — Functions, Modules, Exceptions, Debugging & OOP

## Student Information
- **Name:** Abdul Wali Khan
- **Student ID:** 10404
- **Semester:** 3rd Semester, BS Artificial Intelligence (BSAI)

## Concepts Practiced
- Functions (`def`, parameters, return values, edge-case handling)
- Local vs. global scope and explicit dependencies
- Modules, imports, and `if __name__ == "__main__":`
- Exception handling (`raise`, `try`, `except`, `else`, `finally`)
- Systematic debugging and condition ordering
- Classes, objects, `__init__`, `self`, attributes, and methods
- Refactoring procedural code into maintainable modules

## Tasks Completed
1. **Function Design & Reuse** (`task01_functions.py`)
2. **Scope & Hidden State** (`task02_scope.py`)
3. **Create and Use Your Own Module** (`task03_modules/score_utils.py`, `task03_modules/main.py`)
4. **Exception Handling** (`task04_exceptions.py`)
5. **Debugging Challenge** (`task05_debugging.py`)
6. **ScoreAnalyzer Class** (`task06_oop.py`)
7. **Refactoring Task** (`task07_refactor/preprocessing.py`, `task07_refactor/analyzer.py`, `task07_refactor/main.py`)
8. **Optional Challenge — Mini ML-Like Classifier** (`optional_classifier.py`)

## Task 2 — Scope Questions
- **Why are the two values different?** Assigning `score = 70` inside `show_score()` creates a separate local variable that shadows the global variable without modifying it.
- **Local variable:** `score = 70` inside `show_score()`.
- **Global variable:** `score = 90` at module level.
- **Why explicit parameters matter:** Passing `threshold` as a parameter removes hidden global state, making the function predictable, easier to test with different values, and reusable across modules.

## Task 3 — Main Guard Question
- **Purpose of `if __name__ == "__main__":`:** It ensures demo or test code runs only when the file is executed directly (`python score_utils.py`) and does **not** run when the file is imported as a module (`from score_utils import ...`).

## Task 4 — Exception Handling Test Cases

| Case | Input (`obtained`, `total`) | Expected Result | Actual Result |
| :--- | :--- | :--- | :--- |
| Valid | `80`, `100` | `Percentage: 80.00%` | `Percentage: 80.00%` |
| Negative obtained | `-5`, `100` | `Invalid input: Obtained marks cannot be negative.` | `Invalid input: Obtained marks cannot be negative.` |
| Obtained > total | `120`, `100` | `Invalid input: Obtained marks cannot be greater than total marks.` | `Invalid input: Obtained marks cannot be greater than total marks.` |
| Zero total | `80`, `0` | `Invalid input: Total marks must be greater than 0.` | `Invalid input: Total marks must be greater than 0.` |
| Non-numeric | `abc`, `100` | `Invalid input: could not convert string to float...` | `Invalid input: could not convert string to float...` |

## Task 5 — Debugging Notes
- **Expected output:** `Average: 75.00`, `Result: Pass` (and for averages >= 85, `Excellent`).
- **Actual buggy output:** `Average: 22.5`, `Result: Fail`.
- **First bug location & cause:** In `calculate_average()`, `total = score` overwrote `total` on each iteration instead of adding to it, leaving only the last value (`90 / 4 = 22.5`).
- **Fix:** Changed `total = score` to `total += score`.
- **Second bug (condition order in `classify()`):** `if average >= 50:` appeared before `elif average >= 85:`, so scores of 85+ were caught by the first branch and returned `"Pass"` instead of `"Excellent"`.
- **Fix:** Checked `if average >= 85:` first, then `elif average >= 50:`.
- **Corrected output:** `Average: 75.00`, `Result: Pass` (and `Average: 90.00`, `Result: Excellent` on high scores).

## Design Decisions
- **Functions** were used for stateless transformations and calculations (`clean_scores`, `calculate_average`, `is_passing`).
- **Classes** (`ScoreAnalyzer`, `ThresholdClassifier`) were used where state (`self.scores`, `self.threshold`) and related operations belong together.
- **`main.py`** only coordinates the workflow (input → cleaning → analysis → output) without embedding detailed cleaning or calculation logic.

## AI Engineering Relevance
Modularity lets teams separate data preprocessing, modeling, and evaluation into clean files. Exception handling catches bad inputs before they crash training or inference pipelines. Systematic debugging isolates logic errors quickly, and OOP mirrors how real ML libraries (like scikit-learn) bundle configuration, state, `predict()`, and `evaluate()`.

## AI Usage Log

### Tool Used
AI Assistant (Gemini)

### What I Asked
- Organize and package all Week 3 lab files, module folders, debugging documentation, and `README.md` into a ZIP archive.

### What I Used
- The complete `labs/week03/` directory structure, Python scripts, refactored modules, and `README.md` documentation.

### What I Verified or Changed Myself
- Executed each script and module directly from the terminal to verify outputs, edge cases, and imports.
