# M3 Lesson 2 - Arguments
# Arguments are values passed to a function.

# Positional arguments
def student(name, age):
    print("Name:", name)
    print("Age:", age)

student("Rahul", 15)


# Multiple arguments
def add(a, b):
    print("Sum:", a + b)

add(10, 20)


# Default argument
def greet(name="Student"):
    print("Hello", name)

greet()
greet("Aarav")


# Variable number of arguments (*args)
def total(*numbers):
    print("Numbers:", numbers)
    print("Total:", sum(numbers))

total(10, 20)
total(10, 20, 30, 40)


# Keyword-style arguments
def introduce(name, age):
    print(name, "is", age, "years old.")

introduce(age=16, name="Riya")
