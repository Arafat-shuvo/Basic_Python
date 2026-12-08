# if, elif, and else
marks = float(input("Enter your marks (0-100): "))

if not 0 <= marks <= 100:
    print("Please enter a value from 0 to 100.")
elif marks >= 80:
    print("Grade: A+")
elif marks >= 70:
    print("Grade: A")
elif marks >= 60:
    print("Grade: A-")
elif marks >= 50:
    print("Grade: B")
elif marks >= 40:
    print("Grade: C")
elif marks >= 33:
    print("Grade: D")
else:
    print("Grade: F")
