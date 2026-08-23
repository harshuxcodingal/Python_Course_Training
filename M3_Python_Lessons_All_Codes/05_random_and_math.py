# M3 Lesson 5 - Random and Math Module

import random
import math


# Random number
number = random.randint(1, 10)
print("Random number:", number)


# Random choice
fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Random fruit:", random.choice(fruits))


# Shuffle a list
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print("Shuffled:", numbers)


# Math module
print("Square root:", math.sqrt(25))
print("Power:", math.pow(2, 3))
print("Ceiling:", math.ceil(4.2))
print("Floor:", math.floor(4.8))
print("Factorial:", math.factorial(5))
print("Pi:", math.pi)


# Mini dice program
dice = random.randint(1, 6)
print("You rolled:", dice)
