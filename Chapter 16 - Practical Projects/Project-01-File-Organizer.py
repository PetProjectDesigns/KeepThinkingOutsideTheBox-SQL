"""
FILE CHAOS ORGANIZER
--------------------

This script helps people who struggle with executive dysfunction
by automatically cleaning up a messy folder (like Downloads).

It *watches* a folder and moves files into subfolders based on
their file extension.

Example:
    picture.jpg  → Images/
    resume.pdf   → Documents/
    song.mp3     → Audio/

Key Python Concepts:
- os module: lets Python talk to your computer's folders
- shutil module: lets Python move/copy files
- time module: lets us pause between checks
- if/elif logic: lets us decide "if file ends with X, do Y"

This script is intentionally simple, slow-paced, and heavily commented.
Perfect for beginners and ADHD brains that need clarity, not chaos.
"""

import os
import shutil
import time

# ------------------------------------------------------------
# 1. USER SETTINGS
# ------------------------------------------------------------

# The folder you want to keep clean.
# You can change this to any folder path on your computer.
FOLDER_TO_WATCH = r"C:\Users\YourName\Downloads"

# How often the script checks the folder (in seconds).
# 5 seconds = gentle, not overwhelming.
CHECK_INTERVAL = 5

# A dictionary that maps file extensions to folder names.
# You can add or remove categories as you like.
FILE_CATEGORIES = {
    ".pdf": "Documents",
    ".doc": "Documents",
    ".docx": "Documents",
    ".txt": "Text",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".png": "Images",
    ".gif": "Images",
    ".mp3": "Audio",
    ".wav": "Audio",
    ".mp4": "Video",
    ".mov": "Video",
    ".zip": "Archives",
    ".rar": "Archives",
    ".csv": "Data",
    ".xlsx": "Spreadsheets",
}

# ------------------------------------------------------------
# 2. HELPER FUNCTION: CREATE SUBFOLDERS IF THEY DON'T EXIST
# ------------------------------------------------------------

def ensure_folder_exists(path):
    """
    If the folder doesn't exist, create it.
    This prevents errors and keeps things smooth.
    """
    if not os.path.exists(path):
        os.makedirs(path)


# ------------------------------------------------------------
# 3. MAIN FUNCTION: SORT FILES
# ------------------------------------------------------------

def sort_files():
    """
    Looks at every file in the folder.
    If the file's extension matches one of our categories,
    move it into the correct subfolder.
    """
    for filename in os.listdir(FOLDER_TO_WATCH):

        # Build the full path to the file
        full_path = os.path.join(FOLDER_TO_WATCH, filename)

        # Skip folders — we only want to move files
        if os.path.isdir(full_path):
            continue

        # Get the file extension (e.g., ".pdf")
        _, extension = os.path.splitext(filename)
        extension = extension.lower()  # normalize to lowercase

        # Check if we know what to do with this extension
        if extension in FILE_CATEGORIES:

            # Determine the correct subfolder
            category_folder = os.path.join(
                FOLDER_TO_WATCH,
                FILE_CATEGORIES[extension]
            )

            # Make sure the folder exists
            ensure_folder_exists(category_folder)

            # Build the destination path
            destination = os.path.join(category_folder, filename)

            # Move the file
            shutil.move(full_path, destination)

            print(f"Moved: {filename} → {FILE_CATEGORIES[extension]}/")


# ------------------------------------------------------------
# 4. LOOP FOREVER (GENTLY)
# ------------------------------------------------------------

print(" File Chaos Organizer is now watching your folder...")
print(f" Watching: {FOLDER_TO_WATCH}")
print("Press CTRL+C to stop.\n")

while True:
    sort_files()          # Clean up the folder
    time.sleep(CHECK_INTERVAL)  # Wait a bit before checking again