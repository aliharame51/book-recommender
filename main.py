import tkinter as tk
from tkinter import ttk, messagebox

# DATABASE FILE
DATA_FILE = "books_data.txt"

# BOOK LIST
BOOK_LIST = [
    "1984", "Brave New World", "Dune", "Ender's Game",
    "Fahrenheit 451", "Foundation", "Mistborn", "Neuromancer",
    "The Hobbit", "The Lord of the Rings", "The Name of the Wind",
    "Harry Potter"
]

def save_to_file(username, book, rating):
    try:
        with open(DATA_FILE, "a") as file:
            file.write(f"{username},{book},{rating}\n")
    except Exception as e:
        messagebox.showerror("File Error", f"Could not save: {e}")

def get_recommendation():
    username = entry_user.get().strip()
    selected_book = combo_books.get()
    rating_val = entry_rating.get().strip()

    # Empty fields check
    if not username or not selected_book or not rating_val:
        messagebox.showwarning("Input Error", "All fields are required!")
        return

    # Rating validation
    try:
        rating_int = int(rating_val)
        if not (1 <= rating_int <= 5):
            raise ValueError
    except ValueError:
        messagebox.showwarning("Value Error", "Rating must be a number between 1 and 5!")
        return

    # Save data
    save_to_file(username, selected_book, rating_int)

    # Recommendation logic
    recommendation = None
    try:
        with open(DATA_FILE, "r") as file:
            lines = file.readlines()

        for line in lines:
            parts = line.strip().split(",")
            if len(parts) == 3:
                other_user, other_book, other_rating = parts

                if other_user != username and other_book == selected_book and int(other_rating) >= 4:
                    for second_line in lines:
                        p2 = second_line.strip().split(",")
                        if p2[0] == other_user and p2[1] != selected_book:
                            recommendation = p2[1]
                            break
            if recommendation:
                break

    except FileNotFoundError:
        open(DATA_FILE, "w").close()

    # Show result
    if recommendation:
        label_result.config(text=f"Recommended for you: {recommendation}", fg="green")
    else:
        label_result.config(
            text="Data saved! Not enough matches for a recommendation yet.",
            fg="blue"
        )

def clear_fields():
    entry_user.delete(0, tk.END)
    entry_rating.delete(0, tk.END)
    combo_books.set("")
    label_result.config(text="")

# GUI
root = tk.Tk()
root.title("Ali Book Recommender")
root.geometry("400x500")

tk.Label(root, text="📚 Ali's Book Recommender", font=("Arial", 16, "bold")).pack(pady=15)

# Username
tk.Label(root, text="Enter Your Name:").pack()
entry_user = tk.Entry(root, width=35)
entry_user.pack(pady=5)

# Book selection
tk.Label(root, text="Select a Book:").pack(pady=(10, 0))
combo_books = ttk.Combobox(root, values=BOOK_LIST, width=32, state="readonly")
combo_books.pack(pady=5)

# Rating
tk.Label(root, text="Rate it (1-5):").pack(pady=(10, 0))
entry_rating = tk.Entry(root, width=10)
entry_rating.pack(pady=5)

# Submit button
btn_action = tk.Button(
    root,
    text="Submit & Recommend",
    command=get_recommendation,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 10, "bold")
)
btn_action.pack(pady=15)

# Clear button
btn_clear = tk.Button(
    root,
    text="Clear",
    command=clear_fields,
    bg="#2196F3",
    fg="white",
    font=("Arial", 10, "bold")
)
btn_clear.pack(pady=5)

# Result label
label_result = tk.Label(root, text="", font=("Arial", 11, "italic"), wraplength=350)
label_result.pack(pady=10)

root.mainloop()