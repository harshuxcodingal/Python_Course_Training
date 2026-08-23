# M4 Lesson 5 - Advanced Python Functions

# Function with default argument
def greet(name="Student"):
    print("Hello", name)

greet()
greet("Aarav")


# *args
def total(*numbers):
    return sum(numbers)

print("Total:", total(10, 20))
print("Total:", total(10, 20, 30, 40))


# **kwargs
def student_details(**details):
    for key, value in details.items():
        print(key, ":", value)

student_details(name="Riya", age=16, city="Pune")


# Lambda function
square = lambda x: x * x
print("Square:", square(5))


# Lambda with two arguments
add = lambda a, b: a + b
print("Addition:", add(10, 20))


# map()
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x * x, numbers))
print("Squares:", squares)


# filter()
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even numbers:", even_numbers)


# Nested function
def outer():
    print("Outer function")

    def inner():
        print("Inner function")

    inner()

outer()
