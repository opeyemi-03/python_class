#Write a code asking for a grade and their classes of honor
grade = float(input("Your grade: "))
print("You entered:", grade)

if grade >= 3.5:
    print("First Class Honours")
elif grade >= 3.0:
    print("Second Class Honours (Upper Division)")
elif grade >= 2.0:
    print("Second Class Honours (Lower Division)")
elif grade >= 1.0:
    print("Third Class Honours")
else:
    print("Invalid grade")