# M3 Lesson 1 - Functions
# A function is a reusable block of code.

def greet():
    print("Hello! Welcome to Python.")

greet()


# Function with a parameter
def greet_student(name):
    print("Hello", name)

greet_student("Harshal")
greet_student("Aarav")


# Function that returns a value
def add(a, b):
    return a + b

result = add(10, 20)
print("Sum =", result)


# Another example
def square(number):
    return number * number

print("Square =", square(5))
