"""
M5 Lesson 5 - Abstraction and Polymorphism

Topics:
- Abstraction
- Abstract classes
- Abstract methods
- Polymorphism
- Same method name, different behavior

Abstraction focuses on what an object should do while hiding
unnecessary implementation details.
"""

from abc import ABC, abstractmethod


# Example 1: Abstraction
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


circle = Circle(5)
rectangle = Rectangle(10, 4)

print("Circle area:", circle.area())
print("Rectangle area:", rectangle.area())


# Example 2: Polymorphism
# Both classes have a speak() method, but each behaves differently.
class Dog:
    def speak(self):
        return "Woof!"


class Cat:
    def speak(self):
        return "Meow!"


class Cow:
    def speak(self):
        return "Moo!"


animals = [Dog(), Cat(), Cow()]

for animal in animals:
    print(animal.speak())


# Example 3: Polymorphism with a common method
class Car:
    def move(self):
        print("Car is driving.")


class Boat:
    def move(self):
        print("Boat is sailing.")


class Plane:
    def move(self):
        print("Plane is flying.")


vehicles = [Car(), Boat(), Plane()]

for vehicle in vehicles:
    vehicle.move()


# Key idea:
# Abstraction -> define what must be done.
# Polymorphism -> the same method call can behave differently
# depending on the object.
