"""
M7 Lesson 6 - Restaurant Management System

A beginner-friendly Tkinter project.

Features:
- Menu items with prices
- Quantity selection
- Add items to order
- Calculate total
- Clear order
- Display receipt

Concepts used:
- Tkinter widgets
- grid() and pack()
- Functions
- Variables
- Lists/dictionaries
- Loops
- Input validation
"""

import tkinter as tk
from tkinter import messagebox


MENU = {
    "Burger": 120,
    "Pizza": 250,
    "Pasta": 180,
    "Sandwich": 100,
    "French Fries": 80,
    "Cold Drink": 50
}

order = []


def add_to_order():
    item = item_var.get()
    quantity_text = quantity_entry.get().strip()

    if not item:
        messagebox.showwarning(
            "Select Item",
            "Please select a menu item."
        )
        return

    if not quantity_text.isdigit() or int(quantity_text) <= 0:
        messagebox.showwarning(
            "Invalid Quantity",
            "Please enter a valid quantity."
        )
        return

    quantity = int(quantity_text)
    price = MENU[item]

    order.append({
        "item": item,
        "quantity": quantity,
        "price": price
    })

    update_receipt()

    quantity_entry.delete(0, tk.END)
    quantity_entry.insert(0, "1")


def update_receipt():
    receipt_text.delete("1.0", tk.END)

    total = 0

    receipt_text.insert(
        tk.END,
        "----------- RECEIPT -----------\n"
    )

    for entry in order:
        item_total = entry["price"] * entry["quantity"]
        total += item_total

        receipt_text.insert(
            tk.END,
            f'{entry["item"]} x {entry["quantity"]} = ₹{item_total}\n'
        )

    receipt_text.insert(
        tk.END,
        "\n-------------------------------\n"
    )

    receipt_text.insert(
        tk.END,
        f"TOTAL = ₹{total}\n"
    )


def clear_order():
    order.clear()
    receipt_text.delete("1.0", tk.END)


def show_total():
    total = sum(
        entry["price"] * entry["quantity"]
        for entry in order
    )

    messagebox.showinfo(
        "Order Total",
        f"Your total bill is ₹{total}"
    )


root = tk.Tk()
root.title("Restaurant Management System")
root.geometry("700x600")


# Heading
tk.Label(
    root,
    text="Restaurant Management System",
    font=("Arial", 22)
).pack(pady=15)


# Menu selection frame
selection_frame = tk.Frame(root)
selection_frame.pack(pady=10)

tk.Label(
    selection_frame,
    text="Select Item:"
).grid(row=0, column=0, padx=10, pady=10)

item_var = tk.StringVar()
item_var.set(list(MENU.keys())[0])

item_menu = tk.OptionMenu(
    selection_frame,
    item_var,
    *MENU.keys()
)
item_menu.grid(row=0, column=1, padx=10, pady=10)


tk.Label(
    selection_frame,
    text="Quantity:"
).grid(row=1, column=0, padx=10, pady=10)

quantity_entry = tk.Entry(
    selection_frame,
    width=10
)
quantity_entry.grid(row=1, column=1, padx=10, pady=10)
quantity_entry.insert(0, "1")


# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add to Order",
    command=add_to_order
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Show Total",
    command=show_total
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Clear Order",
    command=clear_order
).grid(row=0, column=2, padx=5)


# Receipt
tk.Label(
    root,
    text="Order Receipt",
    font=("Arial", 16)
).pack(pady=10)

receipt_text = tk.Text(
    root,
    width=60,
    height=18,
    font=("Consolas", 12)
)
receipt_text.pack(padx=20, pady=10)


root.mainloop()
