"""
M7 Lesson 4 - Let's Build a Text Editor

Topics:
- Text widget
- Menus
- Open file
- Save file
- New document
- Scrollbar
- Message boxes
"""

import tkinter as tk
from tkinter import filedialog, messagebox


root = tk.Tk()
root.title("Simple Text Editor")
root.geometry("800x600")

current_file = None


def new_file():
    global current_file

    text_area.delete("1.0", tk.END)
    current_file = None
    root.title("Simple Text Editor - New File")


def open_file():
    global current_file

    filename = filedialog.askopenfilename(
        filetypes=[
            ("Text Files", "*.txt"),
            ("Python Files", "*.py"),
            ("All Files", "*.*")
        ]
    )

    if not filename:
        return

    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        text_area.delete("1.0", tk.END)
        text_area.insert("1.0", content)

        current_file = filename
        root.title(f"Simple Text Editor - {filename}")

    except OSError as error:
        messagebox.showerror("Error", str(error))


def save_file():
    global current_file

    if current_file is None:
        save_as()
        return

    try:
        content = text_area.get("1.0", tk.END)

        with open(current_file, "w", encoding="utf-8") as file:
            file.write(content)

        messagebox.showinfo("Saved", "File saved successfully.")

    except OSError as error:
        messagebox.showerror("Error", str(error))


def save_as():
    global current_file

    filename = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("Python Files", "*.py"),
            ("All Files", "*.*")
        ]
    )

    if not filename:
        return

    try:
        content = text_area.get("1.0", tk.END)

        with open(filename, "w", encoding="utf-8") as file:
            file.write(content)

        current_file = filename
        root.title(f"Simple Text Editor - {filename}")

    except OSError as error:
        messagebox.showerror("Error", str(error))


def exit_editor():
    root.destroy()


# Menu bar
menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_command(label="Save As", command=save_as)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_editor)

menu_bar.add_cascade(label="File", menu=file_menu)

root.config(menu=menu_bar)


# Text area + scrollbar
text_frame = tk.Frame(root)
text_frame.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(text_frame)
scrollbar.pack(side="right", fill="y")

text_area = tk.Text(
    text_frame,
    wrap="word",
    yscrollcommand=scrollbar.set,
    font=("Consolas", 12)
)
text_area.pack(fill="both", expand=True)

scrollbar.config(command=text_area.yview)

root.mainloop()
