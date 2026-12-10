# Import tkinter
import tkinter as tk

# Step 1: Create a function to update input field
def press(key):
    entry.insert(tk.END, key)

# Step 2: Create a function to evaluate the expression in the input field
def calculate():
    try:
        expression = entry.get().replace("^", "**") # Replace ^ with Python's exponentiation **
        result = eval(expression)
        entry.delete(0, tk.END)  # Clear previous input
        entry.insert(tk.END, result)  # Display result
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")  # Handles invalid input

# Step 3: Create a function to clear input field
def clear():
    entry.delete(0, tk.END)

# Step 4: Create main window
root = tk.Tk()
root.title("Calculator")

# Step 5: Create an input field (textbox)
entry = tk.Entry(root, width=25, font=("Arial", 14), justify="right")
entry.grid(row=0, column=0, columnspan=4)

# Step 6: Create the button layout
buttons = [
    ("1", 1, 0), ("2", 1, 1), ("3", 1, 2), ("+", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("-", 2, 3),
    ("7", 3, 0), ("8", 3, 1), ("9", 3, 2), ("*", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("^", 4, 2), ("/", 4, 3),
    ("%", 5, 0), ("C", 5, 1), ("=", 5, 2)
]

# Step 7: Create the button dynamically
for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, width=8, height=2, font=("Arial", 12), command=calculate)
    elif text == "C":
        btn = tk.Button(root, text=text, width=8, height=2, font=("Arial", 12), command=clear)
    else:
        btn = tk.Button(root, text=text, width=8, height=2, font=("Arial", 12), command=lambda t=text: press(t))
    btn.grid(row=row, column=col)

# Step 8: Run application
root.mainloop()