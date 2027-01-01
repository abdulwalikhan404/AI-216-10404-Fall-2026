"""Lab 03 - Task 4: Exception Handling (Percentage Calculator)."""


def calculate_percentage(obtained, total):
    """Validate marks and return the calculated percentage."""
    if total <= 0:
        raise ValueError("Total marks must be greater than 0.")
    if obtained < 0:
        raise ValueError("Obtained marks cannot be negative.")
    if obtained > total:
        raise ValueError("Obtained marks cannot be greater than total marks.")
    return (obtained / total) * 100


if __name__ == "__main__":
    try:
        obtained_input = float(input("Enter obtained marks: "))
        total_input = float(input("Enter total marks: "))
        percentage = calculate_percentage(obtained_input, total_input)
    except ValueError as error:
        print(f"Invalid input: {error}")
    else:
        print(f"Percentage: {percentage:.2f}%")
    finally:
        print("Calculation attempt finished.")
