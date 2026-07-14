# Checking Student Eligibility


age = int(input("Enter your age: "))

marks = int(input("Enter your marks: "))


# AND Operator

if age >= 18 and marks >= 60:
    print("Eligible for admission")

else:
    print("Not Eligible")



# OR Operator

attendance = int(input("Enter attendance percentage: "))


if attendance >= 75 or marks >= 90:
    print("Allowed for exam")

else:
    print("Not allowed")



# NOT Operator

is_banned = False


if not is_banned:
    print("User can access the website")



# Combining Logical Operators


if age >= 18 and marks >= 70 or attendance >= 90:
    print("Special Permission Granted")

else:
    print("Permission Denied")