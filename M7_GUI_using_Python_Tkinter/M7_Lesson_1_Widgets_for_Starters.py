"""
M7 Lesson 1 - Widgets for Starters

Topics:
- Tkinter window
- Label
- Button
- Entry
- Message boxes
- Basic widget configuration
"""

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Widgets for Starters")
root.geometry("500x350")

title_label = tk.Label(
    root,
    text="Welcome to Tkinter!",
    font=("Arial", 20)
)
title_label.pack(pady=20)

name_label = tk.Label(root, text="Enter your name:")
name_label.pack()

name_entry = tk.Entry(root, width=30)
name_entry.pack(pady=10)


def say_hello():
    name = name_entry.get().strip()

    if name:
        messagebox.showinfo("Greeting", f"Hello, {name}!")
    else:
        messagebox.showwarning("Missing Name", "Please enter your name.")


hello_button = tk.Button(
    root,
    text="Say Hello",
    command=say_hello
)
hello_button.pack(pady=10)

clear_button = tk.Button(
    root,
    text="Clear",
    command=lambda: name_entry.delete(0, tk.END)
)
clear_button.pack()

root.mainloop()
