# M3 Lesson 3 - Keywords
# Keyword arguments let us pass values using parameter names.

def student(name, age, city):
    print("Name:", name)
    print("Age:", age)
    print("City:", city)

student(name="Aarav", age=15, city="Pune")


# Keyword arguments can be given in a different order
student(city="Mumbai", name="Riya", age=16)


# Default values + keyword arguments
def order(item, quantity=1, price=100):
    total = quantity * price
    print("Item:", item)
    print("Quantity:", quantity)
    print("Total:", total)

order("Pen")
order(item="Notebook", quantity=3, price=50)


# **kwargs collects keyword arguments
def show_details(**details):
    print(details)

show_details(name="Aarav", age=15, city="Pune")
