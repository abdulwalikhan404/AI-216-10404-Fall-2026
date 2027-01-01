# Lab 02 — Python Fundamentals for Problem Solving

## Student Information
- **Name:** Abdul Wali Khan
- **Student ID:** 10404
- **Semester:** 3rd Semester, BS Artificial Intelligence (BSAI)

## Concepts Practiced
- Variables and data types (`int`, `float`, `bool`, `str`, `list`)
- Arithmetic, comparison, and logical operators
- Conditionals (`if`, `elif`, `else`) and boundary checking
- Loops (`for` and `while`), counters, and accumulators
- Functions (`def`, parameters, and `return` values)
- Problem decomposition (`Input -> Processing -> Output`)

## Tasks Completed
1. **Daily Expense Tracker** (`task01_expense_tracker.py`)
2. **Internet Package Advisor** (`task02_package_advisor.py`)
3. **Temperature Monitoring** (`task03_temperature_monitor.py`)
4. **Model Score Analysis** (`task04_score_analysis.py`)
5. **Applicant Eligibility** (`task05_eligibility.py`)
6. **Functions** (`task06_functions.py`)
7. **Problem Decomposition Challenge — Option A: Electricity Usage** (`task07_decomposition.py`)
8. **Optional Challenge — Menu with `while` Loop** (`optional_menu.py`)

## Boundary / Test Cases

| Task | Input | Expected | Actual | Pass? |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Food=450, Transport=200, Other=150, Budget=1000 | Within budget (remaining 200) | Within budget (remaining 200) | Yes |
| 1 | Food=500, Transport=300, Other=200, Budget=1000 | Exactly at budget (remaining 0) | Exactly at budget (remaining 0) | Yes |
| 1 | Food=600, Transport=300, Other=250, Budget=1000 | Over budget (remaining -150) | Over budget (remaining -150) | Yes |
| 2 | 0 GB | Basic | Basic | Yes |
| 2 | 5 GB | Basic | Basic | Yes |
| 2 | 5.1 GB | Standard | Standard | Yes |
| 2 | 15 GB | Standard | Standard | Yes |
| 2 | 15.1 GB | Premium | Premium | Yes |
| 2 | -1 GB | Invalid — usage cannot be negative | Invalid — usage cannot be negative | Yes |
| 5 | Age=19, Score=72, Prereq=True | Eligible | Eligible | Yes |
| 5 | Age=18, Score=60, Prereq=True | Eligible | Eligible | Yes |
| 5 | Age=17, Score=55, Prereq=False | Not eligible (all 3 unmet) | Not eligible (all 3 unmet) | Yes |

## What I Found Difficult
- Making sure boundary values (`<=` vs `<`) were handled accurately across every task.
- Remembering to use separate `if` statements in Task 5 instead of `elif` so all unmet requirements print.

## What I Learned
- Why whole numbers should be used for exact equality checks instead of floating-point numbers.
- How separating logic into functions with `return` values makes code reusable and easier to test.
- How to prevent `ZeroDivisionError` by checking for empty lists or zero totals before dividing.

## AI Engineering Relevance
- **Data processing:** Loops and conditionals classify, filter, and clean raw data records.
- **Validation:** Boundary checks reject invalid inputs (like negative values or missing prerequisites) before they enter a pipeline.
- **Model evaluation:** Counting scores against a threshold and calculating averages/percentages mirrors real classification metric evaluation.
- **AI application code:** Functions and interactive loops form the building blocks of modular services, APIs, and CLI tools.

## AI Usage Log

### Tool Used
AI Assistant (Gemini)

### What I Asked
- Generate the complete Week 2 lab structure, Python solutions for Tasks 1–7 and the optional menu challenge, and a documented `README.md` packaged as a ZIP archive.

### What I Used
- The Python scripts inside `labs/week02/`, boundary test case table, and Week 2 `README.md` template.

### What I Verified or Changed Myself
- Ran each script from the repository root to verify outputs matched the expected summaries.
- Reviewed boundary conditions, variable names, and function return values before committing to GitHub.
