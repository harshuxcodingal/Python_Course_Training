# Student Result Checker

marks = int(input("Enter your marks: "))


if marks >= 90:
    print("Grade A")

elif marks >= 75:
    print("Grade B")

elif marks >= 50:
    print("Grade C")

else:
    print("Fail")


# Simple Login System

password = input("Enter password: ")

if password == "python123":
    print("Login Successful")

else:
    print("Wrong Password")