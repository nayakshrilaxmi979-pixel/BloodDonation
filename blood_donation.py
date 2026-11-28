# Blood Donation Eligibility
import sys

def check_eligibility(age, weight):
    if 18 <= age <= 65 and weight >= 50:
        return "Eligible for blood donation"
    else:
        return "Not eligible for blood donation"

if __name__ == "__main__":
    age = int(sys.argv[1])
    weight = float(sys.argv[2])

    result = check_eligibility(age, weight)

    print("\n------ Blood Donation Report ------")
    print("Age:", age)
    print("Weight:", weight, "kg")
    print("Eligibility Status:", result)
print("Eligibility Status:", result)