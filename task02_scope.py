"""Lab 03 - Task 2: Scope & Hidden State."""

# Part A — Observe Scope
score = 90


def show_score():
    score = 70  # Local variable (does not modify global score)
    print("Inside function:", score)


# Part B — Refactor Hidden State
def is_qualified(score, threshold=0.85):
    """Return True if score meets or exceeds the explicit threshold."""
    return score >= threshold


if __name__ == "__main__":
    print("=== Part A: Scope Observation ===")
    show_score()
    print("Outside function:", score)

    print("\n=== Part B: Refactored Explicit Threshold ===")
    print("is_qualified(0.90, 0.85):", is_qualified(0.90, 0.85))
    print("is_qualified(0.85, 0.85):", is_qualified(0.85, 0.85))
    print("is_qualified(0.75, 0.85):", is_qualified(0.75, 0.85))
    print("is_qualified(0.75, 0.70):", is_qualified(0.75, 0.70))
