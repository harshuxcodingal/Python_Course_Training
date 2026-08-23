# M4 Lesson 3 - All About Dictionary

# Creating a dictionary
student = {
    "name": "Aarav",
    "age": 15,
    "marks": 92,
    "city": "Pune"
}

print(student)

# Accessing values
print("Name:", student["name"])
print("Marks:", student["marks"])

# Using get()
print("Age:", student.get("age"))

# Adding a new key-value pair
student["grade"] = "A"
print("After adding:", student)

# Updating a value
student["marks"] = 95
print("After updating:", student)

# Removing a key
student.pop("city")
print("After removing:", student)

# Keys
print("Keys:", student.keys())

# Values
print("Values:", student.values())

# Items
print("Items:", student.items())

# Loop through dictionary
for key, value in student.items():
    print(key, ":", value)

# Check if a key exists
if "name" in student:
    print("Name exists in dictionary.")
