"""
M7 Lesson 5 - Denomination Calculator

Topics:
- Tkinter Entry
- Labels and Buttons
- Functions
- Getting user input
- Calculating currency denominations
- Displaying results

Example:
For ₹786, the calculator determines how many notes/coins are needed
using the available denominations.
"""

import tkinter as tk
from tkinter import messagebox


DENOMINATIONS = [500, 200, 100, 50, 20, 10, 5, 2, 1]


def calculate_denominations():
    value = amount_entry.get().strip()

    if not value.isdigit():
        messagebox.showerror(
            "Invalid Input",
            "Please enter a positive whole number."
        )
        return

    amount = int(value)

    if amount < 0:
        messagebox.showerror(
            "Invalid Amount",
            "Amount cannot be negative."
        )
        return

    remaining = amount
    result_lines = []

    for denomination in DENOMINATIONS:
        count = remaining // denomination

        if count > 0:
            result_lines.append(
                f"₹{denomination}: {count}"
            )
            remaining %= denomination

    if not result_lines:
        result_lines.append("No denominations needed.")

    result_text.set(
        f"Amount: ₹{amount}\n\n" +
        "\n".join(result_lines)
    )


def clear():
    amount_entry.delete(0, tk.END)
    result_text.set("")


root = tk.Tk()
root.title("Denomination Calculator")
root.geometry("450x500")

tk.Label(
    root,
    text="Denomination Calculator",
    font=("Arial", 20)
).pack(pady=20)

tk.Label(
    root,
    text="Enter amount:"
).pack()

amount_entry = tk.Entry(
    root,
    width=25,
    font=("Arial", 14)
)
amount_entry.pack(pady=10)

tk.Button(
    root,
    text="Calculate",
    command=calculate_denominations
).pack(pady=5)

tk.Button(
    root,
    text="Clear",
    command=clear
).pack(pady=5)

result_text = tk.StringVar()

result_label = tk.Label(
    root,
    textvariable=result_text,
    font=("Consolas", 14),
    justify="left"
)
result_label.pack(pady=25)

root.mainloop()
