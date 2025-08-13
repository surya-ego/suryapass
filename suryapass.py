import random
import string
import tkinter as tk
from tkinter import messagebox

def generate_password():
    try:
        length = int(length_entry.get())
        if length < 8:
            messagebox.showwarning("Weak Password", "Use at least 8 characters for a strong password.")
            return

        lower = string.ascii_lowercase
        upper = string.ascii_uppercase
        digits = string.digits
        symbols = string.punctuation
        all_chars = lower + upper + digits + symbols

        password = [
            random.choice(lower),
            random.choice(upper),
            random.choice(digits),
            random.choice(symbols)
        ]
        password += random.choices(all_chars, k=length - 4)
        random.shuffle(password)
        final_password = ''.join(password)

        result_var.set(final_password)

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number.")

def copy_to_clipboard():
    root.clipboard_clear()
    root.clipboard_append(result_var.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")

# GUI Setup
root = tk.Tk()
root.title("Strong Password Generator")
root.geometry("400x250")
root.resizable(False, False)
root.config(bg="#2c3e50")

# Styling
label_style = {"bg": "#2c3e50", "fg": "white", "font": ("Arial", 12)}
entry_style = {"bg": "#ecf0f1", "font": ("Arial", 12)}

# Widgets
tk.Label(root, text="Enter Password Length:", **label_style).pack(pady=10)
length_entry = tk.Entry(root, width=10, **entry_style, justify='center')
length_entry.pack()

tk.Button(root, text="Generate Password", command=generate_password, bg="#27ae60", fg="white", font=("Arial", 12)).pack(pady=15)

result_var = tk.StringVar()
result_entry = tk.Entry(root, textvariable=result_var, width=30, font=("Arial", 12), justify='center')
result_entry.pack()

tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard, bg="#2980b9", fg="white", font=("Arial", 12)).pack(pady=10)

# Run the app
root.mainloop()