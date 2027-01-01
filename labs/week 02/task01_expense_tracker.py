# Input: Daily food, transport, and other expenses, plus daily budget (whole numbers in PKR).
# Processing: Compute total expense and remaining budget; compare total to budget using if/elif/else.
# Output: Total expense, remaining budget, and budget status (Within, Exactly at, or Over budget).

"""Lab 02 - Task 1: Daily Expense Tracker."""

food_expense = 450
transport_expense = 200
other_expense = 150
daily_budget = 1000

total_expense = food_expense + transport_expense + other_expense
remaining_budget = daily_budget - total_expense

if total_expense < daily_budget:
    status = "Within budget"
elif total_expense == daily_budget:
    status = "Exactly at budget"
else:
    status = "Over budget"

print(f"Total expense: {total_expense}")
print(f"Remaining budget: {remaining_budget}")
print(f"Status: {status}")
