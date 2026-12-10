"""
BULK FILE RENAMER — GUI VERSION
-------------------------------

This version uses Tkinter to create a simple graphical interface.
Perfect for ADHD brains that prefer clicking over typing paths.

Features:
- Folder picker (no more typing long paths!)
- File type filter (e.g., .jpg, .png)
- Base name input (e.g., Project_Alpha)
- Starting number input
- Big friendly button to rename everything

Key Concepts:
- Tkinter GUI basics
- os.listdir() to get files
- os.rename() to rename files
- f-strings for clean naming patterns
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox

# ------------------------------------------------------------
# 1. MAIN RENAMING FUNCTION
# ------------------------------------------------------------

def bulk_rename(folder_path, base_name, file_types, start_number):
    """
    Renames files in the chosen folder based on user settings.
    """

    # Get all items in the folder
    files = os.listdir(folder_path)

    # Sort alphabetically for predictable numbering
    files.sort()

    counter = start_number

    for filename in files:

        # Build full path
        old_path = os.path.join(folder_path, filename)

        # Skip folders
        if os.path.isdir(old_path):
            continue

        # Extract extension
        _, extension = os.path.splitext(filename)
        extension = extension.lower()

        # Skip files that don't match the filter
        if extension not in file_types:
            continue

        # Build new filename
        new_filename = f"{base_name}_{counter:02d}{extension}"

        # Build new full path
        new_path = os.path.join(folder_path, new_filename)

        # Rename the file
        os.rename(old_path, new_path)

        counter += 1

    # Show success message
    messagebox.showinfo("Success", "All matching files have been renamed!")


# ------------------------------------------------------------
# 2. GUI SETUP
# ------------------------------------------------------------

# Create the main window
root = tk.Tk()
root.title("Bulk File Renamer")
root.geometry("450x300")

# ------------------------------------------------------------
# 3. GUI HELPER FUNCTIONS
# ------------------------------------------------------------

def choose_folder():
    """Opens a folder picker dialog and updates the entry box."""
    folder = filedialog.askdirectory()
    folder_entry.delete(0, tk.END)
    folder_entry.insert(0, folder)

def run_renamer():
    """Collects user input and runs the renaming function."""

    folder_path = folder_entry.get().strip()
    base_name = base_entry.get().strip()
    file_types_raw = types_entry.get().strip()
    start_number_raw = start_entry.get().strip()

    # Validate folder
    if not os.path.isdir(folder_path):
        messagebox.showerror("Error", "Please choose a valid folder.")
        return

    # Validate base name
    if base_name == "":
        messagebox.showerror("Error", "Please enter a base name.")
        return

    # Validate file types
    if file_types_raw == "":
        messagebox.showerror("Error", "Please enter at least one file extension.")
        return

    # Convert ".jpg,.png" → [".jpg", ".png"]
    file_types = [ext.strip().lower() for ext in file_types_raw.split(",")]

    # Validate starting number
    try:
        start_number = int(start_number_raw)
    except ValueError:
        messagebox.showerror("Error", "Starting number must be an integer.")
        return

    # Run the renamer
    bulk_rename(folder_path, base_name, file_types, start_number)


# ------------------------------------------------------------
# 4. GUI LAYOUT
# ------------------------------------------------------------

# Folder selection
tk.Label(root, text="Folder to clean:").pack()
folder_entry = tk.Entry(root, width=50)
folder_entry.pack()
tk.Button(root, text="Choose Folder", command=choose_folder).pack(pady=5)

# Base name
tk.Label(root, text="Base name (e.g., Project_Alpha):").pack()
base_entry = tk.Entry(root, width=50)