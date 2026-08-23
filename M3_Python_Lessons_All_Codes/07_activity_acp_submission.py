# M3 Activity / ACP Submission
# Mini project using functions, arguments, random, math,
# exception handling and date/time.

import random
import math
import datetime


def lemonade_price(cups, price_per_cup=20):
    return cups * price_per_cup


def get_cups():
    try:
        cups = int(input("How many cups of lemonade do you want? "))

        if cups < 0:
            raise ValueError("Number of cups cannot be negative.")

        return cups

    except ValueError as error:
        print("Invalid input:", error)
        return 0


def show_order(cups):
    price = lemonade_price(cups)

    print("\n----- LEMONADE ORDER -----")
    print("Cups:", cups)
    print("Price per cup: ₹20")
    print("Total: ₹", price)
    print("Lucky number:", random.randint(1, 100))
    print("Square root of cups:", math.sqrt(cups) if cups >= 0 else 0)
    print("Order date:", datetime.date.today())


cups = get_cups()

if cups > 0:
    show_order(cups)
else:
    print("No order placed.")
