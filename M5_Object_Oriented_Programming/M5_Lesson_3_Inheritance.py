"""
M5 Lesson 3 - Inheritance

Topics:
- Parent class
- Child class
- Inheriting methods and attributes
- Adding new methods to a child class
- Overriding a parent method
- super()

Inheritance allows a child class to reuse code from a parent class.
"""

# Example 1: Basic inheritance
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")


class Dog(Animal):
    def bark(self):
        print(f"{self.name} says: Woof!")


dog = Dog("Bruno")

# These methods come from Animal.
dog.eat()
dog.sleep()

# This method belongs to Dog.
dog.bark()


# Example 2: Using super()
class Person:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Name:", self.name)


class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def show_subject(self):
        print("Subject:", self.subject)


teacher = Teacher("Mr. Sharma", "Python")

teacher.show_name()
teacher.show_subject()


# Example 3: Method overriding
class Vehicle:
    def move(self):
        print("The vehicle is moving.")


class Car(Vehicle):
    def move(self):
        print("The car is driving.")


vehicle = Vehicle()
car = Car()

vehicle.move()
car.move()


# Key idea:
# Parent class -> common features
# Child class -> inherited features + its own features
