"""
M7 Lesson 2 - Tkinter Geometry Managers

Topics:
- pack()
- grid()
- place()
- Organizing widgets
- Frames

Only one geometry manager should normally be used for the same parent
container. Frames can be used to combine different layouts.
"""

import tkinter as tk

root = tk.Tk()
root.title("Tkinter Geometry Managers")
root.geometry("600x450")

# ------------------------------------------------------------
# 1. PACK
# ------------------------------------------------------------
pack_frame = tk.Frame(root, bd=2, relief="solid")
pack_frame.pack(fill="x", padx=10, pady=10)

tk.Label(
    pack_frame,
    text="PACK Example",
    font=("Arial", 14)
).pack(pady=5)

tk.Button(pack_frame, text="Top Button").pack(side="left", padx=10)
tk.Button(pack_frame, text="Another Button").pack(side="left", padx=10)


# ------------------------------------------------------------
# 2. GRID
# ------------------------------------------------------------
grid_frame = tk.Frame(root, bd=2, relief="solid")
grid_frame.pack(fill="x", padx=10, pady=10)

tk.Label(
    grid_frame,
    text="GRID Example",
    font=("Arial", 14)
).grid(row=0, column=0, columnspan=2, pady=5)

tk.Label(grid_frame, text="Name:").grid(row=1, column=0, padx=10, pady=5)
name_entry = tk.Entry(grid_frame)
name_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(grid_frame, text="Age:").grid(row=2, column=0, padx=10, pady=5)
age_entry = tk.Entry(grid_frame)
age_entry.grid(row=2, column=1, padx=10, pady=5)


# ------------------------------------------------------------
# 3. PLACE
# ------------------------------------------------------------
place_frame = tk.Frame(root, bd=2, relief="solid", height=120)
place_frame.pack(fill="x", padx=10, pady=10)
place_frame.pack_propagate(False)

tk.Label(
    place_frame,
    text="PLACE Example",
    font=("Arial", 14)
).place(x=10, y=10)

tk.Button(
    place_frame,
    text="Positioned Button"
).place(x=220, y=50)

root.mainloop()
