# Input: Data usage in GB from the user (converted to float).
# Processing: Reject negative values; otherwise classify into Basic, Standard, or Premium.
# Output: Recommended internet package or invalid input message.

"""Lab 02 - Task 2: Internet Package Advisor."""

usage = float(input("Enter your monthly data usage in GB: "))

if usage < 0:
    print("Invalid — usage cannot be negative")
elif 0 <= usage <= 5:
    print(f"Usage: {usage:.2f} GB -> Recommended Package: Basic")
elif 5 < usage <= 15:
    print(f"Usage: {usage:.2f} GB -> Recommended Package: Standard")
else:
    print(f"Usage: {usage:.2f} GB -> Recommended Package: Premium")
