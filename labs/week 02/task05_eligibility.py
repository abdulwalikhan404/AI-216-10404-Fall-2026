# Input: Applicant's age, programming score, and prerequisite completion status (boolean).
# Processing: Check all three eligibility conditions using logical 'and' and individual 'if' checks.
# Output: Whether the applicant is eligible, and if not, every requirement that was not met.

"""Lab 02 - Task 5: Applicant Eligibility."""

age = 19
programming_score = 72
prerequisite_completed = True

if age >= 18 and programming_score >= 60 and prerequisite_completed:
    print("Status: Eligible")
else:
    print("Status: Not eligible")
    if age < 18:
        print("- Age requirement not met")
    if programming_score < 60:
        print("- Programming score requirement not met")
    if not prerequisite_completed:
        print("- Prerequisite course not completed")
