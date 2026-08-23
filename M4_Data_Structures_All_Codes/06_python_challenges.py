# M4 Lesson 6 - Python Challenges

# Challenge 1: Find the largest number
numbers = [10, 45, 23, 89, 12]

largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print("Largest:", largest)


# Challenge 2: Remove duplicates
numbers = [1, 2, 2, 3, 4, 4, 5]

unique_numbers = list(set(numbers))

print("Original:", numbers)
print("Unique:", unique_numbers)


# Challenge 3: Count frequency using dictionary
numbers = [1, 2, 2, 3, 3, 3, 4]

frequency = {}

for number in numbers:
    if number in frequency:
        frequency[number] += 1
    else:
        frequency[number] = 1

print("Frequency:", frequency)


# Challenge 4: Reverse a list
numbers = [1, 2, 3, 4, 5]

print("Reversed:", numbers[::-1])


# Challenge 5: Find even numbers
numbers = [10, 15, 20, 25, 30, 35]

even = []

for number in numbers:
    if number % 2 == 0:
        even.append(number)

print("Even numbers:", even)
