# M4 Lesson 2 - Tuples

# Creating a tuple
fruits = ("Apple", "Banana", "Mango", "Orange")
print(fruits)

# Accessing tuple elements
print("First:", fruits[0])
print("Last:", fruits[-1])

# Tuple length
print("Length:", len(fruits))

# Loop through a tuple
for fruit in fruits:
    print(fruit)

# Tuple with different data types
student = ("Aarav", 15, 92.5)
print(student)

# Tuple unpacking
name, age, marks = student

print("Name:", name)
print("Age:", age)
print("Marks:", marks)

# Count
numbers = (1, 2, 2, 3, 2, 4)
print("Number of 2s:", numbers.count(2))

# Index
print("Index of 3:", numbers.index(3))

# Tuples are immutable
# numbers[0] = 100  # This would give an error
