# M3 Lesson 4 - Exception Handling
# Exception handling prevents the program from crashing unexpectedly.

# Basic try-except
try:
    number = int(input("Enter a number: "))
    print("You entered:", number)
except ValueError:
    print("Please enter a valid number.")


# Division by zero
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print("Answer:", a / b)
except ZeroDivisionError:
    print("You cannot divide by zero.")
except ValueError:
    print("Please enter numbers only.")


# try-except-else-finally
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Invalid input.")
else:
    print("Number =", number)
finally:
    print("Program finished.")


# Raising our own exception
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    print("Age:", age)

try:
    check_age(-5)
except ValueError as error:
    print("Error:", error)
