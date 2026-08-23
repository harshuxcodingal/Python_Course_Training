# M4 Lesson 4 - Sets and Arrays

# ---------------- SETS ----------------

# Creating a set
numbers = {1, 2, 3, 4, 5}
print("Set:", numbers)

# Duplicate values are automatically removed
numbers = {1, 2, 2, 3, 3, 4}
print("Set without duplicates:", numbers)

# Add
numbers.add(10)
print("After add:", numbers)

# Remove
numbers.remove(2)
print("After remove:", numbers)

# Loop
for number in numbers:
    print(number)

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)


# ---------------- ARRAYS ----------------

# Python list can be used like an array
arr = [10, 20, 30, 40, 50]

print("Array:", arr)
print("First element:", arr[0])

for value in arr:
    print(value)

# Modify
arr[2] = 100
print("Modified array:", arr)

# Add
arr.append(60)
print("After append:", arr)
