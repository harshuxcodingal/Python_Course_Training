"""
M5 Lesson 1 - Object-Oriented Programming

Topics:
- Classes and objects
- Attributes
- Methods
- __init__ constructor
- Creating multiple objects

Run this file directly to see the examples.
"""

# Example 1: A simple class
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! My name is {self.name} and I am {self.age} years old.")


student1 = Student("Aarav", 12)
student2 = Student("Riya", 13)

student1.introduce()
student2.introduce()


# Example 2: A class with a method that does some work
class Calculator:
    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b


calc = Calculator()

print("Addition:", calc.add(10, 5))
print("Multiplication:", calc.multiply(10, 5))


# Key idea:
# A class is like a blueprint.
# An object is a real thing created from that blueprint.
