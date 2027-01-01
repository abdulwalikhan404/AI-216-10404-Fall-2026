# Input: A list of temperature readings in Celsius.
# Processing: Loop through each reading, classify as Below Normal, Normal, or High, and count each.
# Output: Category for each reading and final summary counts.

"""Lab 02 - Task 3: Temperature Monitoring."""

temperatures = [21.5, 29.0, 32.5, 18.0, 35.2, 27.8, 14.0]

below_normal_count = 0
normal_count = 0
high_count = 0

for temperature in temperatures:
    if temperature < 15:
        category = "Below Normal"
        below_normal_count += 1
    elif 15 <= temperature <= 30:
        category = "Normal"
        normal_count += 1
    else:
        category = "High"
        high_count += 1
    print(f"Temperature: {temperature:.2f}°C -> {category}")

print("\nSummary:")
print(f"Below Normal: {below_normal_count}")
print(f"Normal: {normal_count}")
print(f"High: {high_count}")
