# Identity Operators

a = [1,2,3]

b = [1,2,3]

c = a


print(a is b)      # False
print(a is c)      # True

print(a is not b)



# Membership Operators


fruits = ["apple", "banana", "mango"]


print("apple" in fruits)

print("orange" in fruits)

print("grapes" not in fruits)



# Bitwise Operators


x = 5

y = 3


# Binary:
# 5 = 101
# 3 = 011


print("AND:", x & y)

print("OR:", x | y)

print("XOR:", x ^ y)

print("Left Shift:", x << 1)

print("Right Shift:", x >> 1)