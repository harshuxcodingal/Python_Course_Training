"""
M7 Lesson 3 - Where's the Event?

Topics:
- Events
- Event binding
- Mouse events
- Keyboard events
- Callback functions
"""

import tkinter as tk

root = tk.Tk()
root.title("Where's the Event?")
root.geometry("600x400")

status = tk.StringVar()
status.set("Try clicking, moving the mouse, or pressing a key.")

label = tk.Label(
    root,
    textvariable=status,
    font=("Arial", 14),
    wraplength=550
)
label.pack(pady=40)


def mouse_click(event):
    status.set(
        f"Mouse clicked at X={event.x}, Y={event.y}"
    )


def mouse_move(event):
    status.set(
        f"Mouse position: X={event.x}, Y={event.y}"
    )


def key_press(event):
    status.set(
        f"You pressed: {event.keysym}"
    )


def button_click():
    status.set("The button was clicked!")


button = tk.Button(
    root,
    text="Click Me",
    command=button_click,
    font=("Arial", 14)
)
button.pack(pady=20)

# Bind events to the window.
root.bind("<Button-1>", mouse_click)
root.bind("<Motion>", mouse_move)
root.bind("<Key>", key_press)

# Make the window able to receive keyboard focus.
root.focus_set()

root.mainloop()
