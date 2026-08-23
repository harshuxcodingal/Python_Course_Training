"""
M5 Lesson 2 - More on Object-Oriented Programming

Topics:
- Instance attributes
- Instance methods
- Updating object data
- Using one class to create many independent objects
- Class attributes
"""

# Example 1: Each object has its own data
class BankAccount:
    bank_name = "Python Bank"  # class attribute

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{amount} withdrawn successfully.")
        else:
            print("Not enough balance.")

    def show_balance(self):
        print(f"{self.owner}'s balance: ₹{self.balance}")


account1 = BankAccount("Aarav", 1000)
account2 = BankAccount("Riya", 2000)

account1.deposit(500)
account1.withdraw(200)

account1.show_balance()
account2.show_balance()

print("Bank:", BankAccount.bank_name)


# Example 2: A class can contain several related methods
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


rectangle = Rectangle(10, 5)

print("Rectangle area:", rectangle.area())
print("Rectangle perimeter:", rectangle.perimeter())


# Key idea:
# Objects made from the same class can store different values,
# while using the same methods.
