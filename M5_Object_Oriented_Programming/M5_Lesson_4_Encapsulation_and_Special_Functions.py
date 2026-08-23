"""
M5 Lesson 4 - Encapsulation and Special Functions

Topics:
- Encapsulation
- Public and protected-style attributes
- Name mangling with __
- Getters and setters
- Special methods / magic methods
- __str__, __len__, __add__

Encapsulation means keeping data and the methods that work with it
together inside a class and controlling how the data is accessed.
"""

# Example 1: Encapsulation with a private-style attribute
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Marks must be between 0 and 100.")


student = Student("Aarav", 85)

print("Marks:", student.get_marks())

student.set_marks(92)
print("Updated marks:", student.get_marks())

student.set_marks(150)


# Example 2: __str__
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"


book = Book("Python Basics", "Alex")
print(book)


# Example 3: __len__
class ShoppingBag:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def __len__(self):
        return len(self.items)


bag = ShoppingBag()
bag.add_item("Apple")
bag.add_item("Bread")
bag.add_item("Milk")

print("Number of items:", len(bag))


# Example 4: __add__
class Score:
    def __init__(self, points):
        self.points = points

    def __add__(self, other):
        return Score(self.points + other.points)

    def __str__(self):
        return str(self.points)


score1 = Score(40)
score2 = Score(35)

total = score1 + score2

print("Total score:", total)


# Key idea:
# Special methods begin and end with double underscores.
# Python automatically calls them in situations such as print(),
# len(), and the + operator.
