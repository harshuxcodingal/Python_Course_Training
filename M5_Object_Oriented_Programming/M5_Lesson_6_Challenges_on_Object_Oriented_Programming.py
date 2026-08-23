"""
M5 Lesson 6 - Challenges on Object-Oriented Programming

This file contains practice challenges using concepts from M5:
- Classes and objects
- Constructors
- Methods
- Inheritance
- Encapsulation
- Special methods
- Polymorphism

Try solving the challenges yourself before looking at the solutions.
"""

# ------------------------------------------------------------
# Challenge 1: Student Class
# ------------------------------------------------------------
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 40:
            return "D"
        else:
            return "F"

    def show_result(self):
        print(f"{self.name}: {self.marks} marks - Grade {self.get_grade()}")


student = Student("Aarav", 82)
student.show_result()


# ------------------------------------------------------------
# Challenge 2: Inheritance
# ------------------------------------------------------------
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Salary: ₹{self.salary}")


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def show_details(self):
        super().show_details()
        print(f"Team size: {self.team_size}")


manager = Manager("Riya", 50000, 6)
manager.show_details()


# ------------------------------------------------------------
# Challenge 3: Encapsulation
# ------------------------------------------------------------
class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def add_money(self, amount):
        if amount > 0:
            self.__balance += amount

    def spend_money(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return True
        return False

    def get_balance(self):
        return self.__balance


wallet = Wallet("Aarav", 1000)

wallet.add_money(500)
wallet.spend_money(250)

print("Wallet balance:", wallet.get_balance())


# ------------------------------------------------------------
# Challenge 4: Special Method
# ------------------------------------------------------------
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} - ₹{self.price}"

    def __add__(self, other):
        return self.price + other.price


product1 = Product("Keyboard", 1200)
product2 = Product("Mouse", 700)

print(product1)
print(product2)
print("Combined price:", product1 + product2)


# ------------------------------------------------------------
# Challenge 5: Polymorphism
# ------------------------------------------------------------
class Bike:
    def start(self):
        print("Bike starts with a button.")


class Car:
    def start(self):
        print("Car starts with a key or button.")


class Scooter:
    def start(self):
        print("Scooter starts with a button.")


vehicles = [Bike(), Car(), Scooter()]

for vehicle in vehicles:
    vehicle.start()


# ------------------------------------------------------------
# Mini Project: Library System
# ------------------------------------------------------------
class LibraryBook:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.__is_available = True

    def borrow(self):
        if self.__is_available:
            self.__is_available = False
            print(f"You borrowed '{self.title}'.")
        else:
            print(f"'{self.title}' is already borrowed.")

    def return_book(self):
        self.__is_available = True
        print(f"You returned '{self.title}'.")

    def is_available(self):
        return self.__is_available

    def __str__(self):
        status = "Available" if self.__is_available else "Borrowed"
        return f"{self.title} by {self.author} - {status}"


book = LibraryBook("Python for Beginners", "Alex")

print(book)
book.borrow()
print(book)
book.borrow()
book.return_book()
print(book)


# Practice ideas:
# 1. Add a method to calculate a student's average marks.
# 2. Create a Teacher class that inherits from Person.
# 3. Add a discount method to Product.
# 4. Create Shape subclasses for Triangle and Square.
# 5. Add a search feature to the Library mini project.
