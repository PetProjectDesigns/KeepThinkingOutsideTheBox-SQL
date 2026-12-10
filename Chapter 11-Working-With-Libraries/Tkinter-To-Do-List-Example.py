# Import tkinter
import tkinter as tk
from tkinter import messagebox

# Step 1: Create the function to add tasks
def add_task():
    task = entry.get()
    if task:
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)  # Clear input after adding
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

# Step 2: Create the function to remove selected task
def remove_task():
    try:
        selected_task = listbox.curselection()[0]
        listbox.delete(selected_task)
    except IndexError:
        messagebox.showwarning("Warning", "Select a task to remove!")

# Step 3: Create the function to clear all tasks
def clear_tasks():
    listbox.delete(0, tk.END)

# Step 4: Create main window
root = tk.Tk()
root.title("To-Do List")

# Step 5: Create input field the tasks
entry = tk.Entry(root, width=40)
entry.pack(pady=5)

# Step 6: Create a button to Add Tasks
add_button = tk.Button(root, text="Add Task", command=add_task)
add_button.pack()

# Step 7: Create a Task List (Listbox)
listbox = tk.Listbox(root, width=40, height=10)
listbox.pack()

# Step 8: Create a button to remove Tasks
remove_button = tk.Button(root, text="Remove Task", command=remove_task)
remove_button.pack()

# Step 9: Create a button to clear Tasks Button
clear_button = tk.Button(root, text="Clear All", command=clear_tasks)
clear_button.pack()

# Step 10: Run application
root.mainloop()