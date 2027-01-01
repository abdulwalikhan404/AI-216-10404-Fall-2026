# Input: Menu choice ("1", "2", or "3") and numeric values from the user.
# Processing: Loop until user chooses "3"; call reused functions from Task 6 for options 1 and 2.
# Output: Pass/fail status, calculated percentage, invalid choice message, or exit confirmation.

"""Lab 02 - Optional Challenge: Interactive Menu with a while Loop."""


def calculate_percentage(obtained, total):
    """Return the percentage of obtained out of total (0 if total is 0)."""
    if total == 0:
        return 0
    return (obtained / total) * 100


def is_passing(score, passing_score):
    """Return True if score meets or exceeds passing_score, else False."""
    return score >= passing_score


def main():
    choice = ""

    while choice != "3":
        print("\n--- AI-216 Utility Menu ---")
        print("1. Check pass/fail")
        print("2. Calculate percentage")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            score = float(input("Enter student score: "))
            passing_score = float(input("Enter passing score: "))
            if is_passing(score, passing_score):
                print("Result: Pass")
            else:
                print("Result: Fail")
        elif choice == "2":
            obtained = float(input("Enter obtained marks: "))
            total = float(input("Enter total marks: "))
            pct = calculate_percentage(obtained, total)
            print(f"Percentage: {pct:.2f}%")
        elif choice == "3":
            print("Exiting menu. Goodbye!")
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
