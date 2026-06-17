name = input("Enter Student Name:")

grade_1 = int(input("Input Grade for Data Science: "))
grade_2 = int(input("Input Grade for Programming: "))
grade_3 = int(input("Input Grade for Web Development: "))
grade_4 = int(input("Input Grade for CyberSecurity: "))

total = grade_1 + grade_2 + grade_3 + grade_4
percentage = total / 4

print("\nStudent Name:", name)
print("Total:", total)
print("Percentage: ", percentage)

if percentage >= 95:
    print("Excellent! A")
elif percentage >= 90:
    print("Very Good! B")
elif percentage >= 85:
    print("Good! C")
elif percentage >= 80:
    print("Fair Enough! D")
elif percentage >= 75:
    print("Passed! E")
else:
    print("Failed!")

