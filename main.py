import tkinter as tk
from modules import favorite_toys

root = tk.Tk()
root.title("Pet Tracker")

# Load favorite toys frame
toys_frame = favorite_toys.get_frame(root)
toys_frame.pack(pady=20)

root.mainloop()
