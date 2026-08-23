# M4 Lesson 1 - Getting Started with Lists

# Creating a list
fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Fruits:", fruits)

# Accessing elements
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])

# Changing an element
fruits[1] = "Grapes"
print("After changing:", fruits)

# Adding elements
fruits.append("Watermelon")
print("After append:", fruits)

# Insert at a specific position
fruits.insert(1, "Pineapple")
print("After insert:", fruits)

# Remove an element
fruits.remove("Mango")
print("After remove:", fruits)

# Remove by index
fruits.pop(0)
print("After pop:", fruits)

# Length
print("Number of fruits:", len(fruits))

# Loop through a list
for fruit in fruits:
    print(fruit)

# Check if an item exists
if "Grapes" in fruits:
    print("Grapes is available!")
