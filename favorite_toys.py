import tkinter as tk
import json
import os

def get_frame(root):
    frame = tk.Frame(root)
    frame.config(padx=10, pady=10)

    # Title
    tk.Label(frame, text="Favorite Toys", font=("Arial", 16, "bold")).pack(pady=5)

    # Input fields
    tk.Label(frame, text="Pet Name:").pack()
    pet_name_entry = tk.Entry(frame, width=40)
    pet_name_entry.pack()

    tk.Label(frame, text="Toy Type:").pack()
    toy_type_entry = tk.Entry(frame, width=40)
    toy_type_entry.pack()

    tk.Label(frame, text="Toy Name:").pack()
    toy_name_entry = tk.Entry(frame, width=40)
    toy_name_entry.pack()

    # Listbox to show saved toys
    toy_listbox = tk.Listbox(frame, width=60, height=10)
    toy_listbox.pack(pady=10)

    # Folder + file path for saving data
    data_folder = "data"
    os.makedirs(data_folder, exist_ok=True)  # Create the folder if it doesn’t exist
    toys_file = os.path.join(data_folder, "toys_data.json")

    # Load saved toys from file
    toys = []
    if os.path.exists(toys_file):
        with open(toys_file, "r") as file:
            try:
                toys = json.load(file)
                for toy in toys:
                    toy_listbox.insert(tk.END, f"{toy['pet']} - {toy['type']} - {toy['name']}")
            except json.JSONDecodeError:
                toys = []

    # Function to save to file
    def save_toys():
        with open(toys_file, "w") as file:
            json.dump(toys, file, indent=4)

    # Add a new toy
    def add_toy():
        pet = pet_name_entry.get().strip()
        toy_type = toy_type_entry.get().strip()
        toy_name = toy_name_entry.get().strip()

        if pet and toy_type and toy_name:
            toy_data = {"pet": pet, "type": toy_type, "name": toy_name}
            toys.append(toy_data)
            toy_listbox.insert(tk.END, f"{pet} - {toy_type} - {toy_name}")
            save_toys()
            pet_name_entry.delete(0, tk.END)
            toy_type_entry.delete(0, tk.END)
            toy_name_entry.delete(0, tk.END)

    # Remove selected toy
    def remove_toy():
        selected = toy_listbox.curselection()
        if selected:
            index = selected[0]
            toy_listbox.delete(index)
            toys.pop(index)
            save_toys()

    # Clear all toys
    def clear_all():
        toy_listbox.delete(0, tk.END)
        toys.clear()
        save_toys()

    # Buttons
    tk.Button(frame, text="Add Toy", command=add_toy).pack(pady=5)
    tk.Button(frame, text="Remove Selected", command=remove_toy).pack(pady=5)
    tk.Button(frame, text="Clear All", command=clear_all).pack(pady=5)

    return frame