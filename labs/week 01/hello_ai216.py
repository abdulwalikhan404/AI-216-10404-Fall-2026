"""Week 1 introductory script for AI-216 Programming for Artificial Intelligence.

Author: Abdul Wali Khan
Student ID: 10404
Program: BS Artificial Intelligence (BSAI) - 3rd Semester
"""

import sys


def main() -> None:
    """Display student details, Python version, and Week 1 reflection."""
    print("=" * 55)
    print("AI-216: Programming for Artificial Intelligence")
    print("=" * 55)
    print("Name:       Abdul Wali Khan")
    print("Student ID: 10404")
    print("Semester:   3rd Semester, BS Artificial Intelligence (BSAI)")
    print(f"Python Version: {sys.version}")
    print("-" * 55)

    print("What Programming for AI means to me:")
    print(
        "Programming for AI is the bridge between mathematical ideas and\n"
        "real-world intelligent systems. It means writing clean, reproducible\n"
        "Python code to process data, train models, and solve practical problems."
    )
    print("=" * 55)


if __name__ == "__main__":
    main()
