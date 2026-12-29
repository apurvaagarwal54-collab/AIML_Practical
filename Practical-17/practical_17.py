"""Practical 17: Rule-based voting, driving and employment eligibility."""

def check_eligibility(age, has_license=False, has_work_authorization=True):
    result = {
        "voting": age >= 18,
        "driving": age >= 18 and has_license,
        "employment": age >= 18 and has_work_authorization,
    }
    return result

if __name__ == "__main__":
    age = int(input("Enter age: "))
    license_answer = input("Do you hold a valid driving license? (y/n): ").strip().lower()
    work_answer = input("Do you have required work authorization? (y/n): ").strip().lower()
    outcomes = check_eligibility(age, license_answer == "y", work_answer == "y")
    print("\nEligibility (illustrative rules; actual laws vary by jurisdiction):")
    for activity, eligible in outcomes.items():
        print(f"{activity.title()}: {'Eligible' if eligible else 'Not eligible'}")
