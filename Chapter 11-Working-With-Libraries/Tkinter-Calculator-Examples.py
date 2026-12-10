# Import tkinter
import tkinter as tk

# Step 1: Create the main window
root = tk.Tk()
root.title("Hello Tkinter")

# Step 2: Create a label
label = tk.Label(root, text="Hello, Tkinter!")
label.pack()

# Create a button
button = tk.Button(root, text="Click Me", command=lambda: print("Button clicked!"))
button.pack()

# Run the application
root.mainloop()