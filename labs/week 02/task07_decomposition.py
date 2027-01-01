# Problem: Classify daily electricity usage (in kWh) into Low, Normal, and High categories and compute percentages.
# Inputs: A list of daily electricity usage values in kWh (daily_usage_kwh).
# Rules: Low < 5 kWh; Normal 5 <= usage <= 10 kWh; High > 10 kWh.
# Repetition: Iterate over each daily usage value in the list using a for loop.
# Outputs: Count and percentage (2 decimal places) for Low, Normal, and High usage.

"""Lab 02 - Task 7: Problem Decomposition Challenge (Option A: Electricity Usage)."""

daily_usage_kwh = [3.2, 5.0, 7.5, 10.0, 12.4, 4.9, 10.1]

total_days = len(daily_usage_kwh)

if total_days == 0:
    print("No electricity usage data provided.")
else:
    low_count = 0
    normal_count = 0
    high_count = 0

    for usage in daily_usage_kwh:
        if usage < 5:
            low_count += 1
        elif 5 <= usage <= 10:
            normal_count += 1
        else:
            high_count += 1

    low_pct = (low_count / total_days) * 100
    normal_pct = (normal_count / total_days) * 100
    high_pct = (high_count / total_days) * 100

    print(f"Low: {low_count} ({low_pct:.2f}%)")
    print(f"Normal: {normal_count} ({normal_pct:.2f}%)")
    print(f"High: {high_count} ({high_pct:.2f}%)")
