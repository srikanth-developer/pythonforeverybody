#conditional statements
age = 18
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

marks = 85
if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
else:
    print("Grade: F")

score = input("Enter Score: ")

try:
    score_in_number = float(score)

    if score_in_number < 0.0 or score_in_number > 1.0:
        print("Bad score")
    elif score_in_number >= 0.9:
        print("A")
    elif score_in_number >= 0.8:
        print("B")
    elif score_in_number >= 0.7:
        print("C")
    elif score_in_number >= 0.6:
        print("D")
    else:
        print("F")

except ValueError:
    print("Bad score")