# Python Expression Challenge


a = 10
b = 5
c = 2


result = a + b * c

print(result)


# Brackets have highest priority

answer = (a + b) * c

print(answer)



# Complex Expression


final_result = (
    a ** 2 +
    b * c -
    (a / b) +
    c ** 3
)


print("Final Result:", final_result)



# User Expression Calculator


num1 = int(input("Enter first number: "))

num2 = int(input("Enter second number: "))


expression = num1 + num2 * 2 - num1 / num2


print("Expression Answer:", expression)