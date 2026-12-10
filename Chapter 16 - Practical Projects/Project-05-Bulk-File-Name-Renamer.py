"""
BULK FILE RENAMER
-----------------

This script renames a whole batch of files at once using a clean,
consistent naming pattern.

Why this helps:
- ADHD brains get derailed by tiny "micro-friction" tasks like
  renaming 40 files one by one.
- This script does all the renaming for you in one go.
- You stay focused on the actual project instead of wrestling with filenames.

Key Concepts:
- os.listdir() to see what's inside a folder
- os.rename() to rename files
- f-strings to build clean, predictable filenames
"""

import os

# ------------------------------------------------------------
# 1. USER SETTINGS
# ------------------------------------------------------------

# The folder where your messy files live
FOLDER_PATH = r"C:\Users\YourName\Desktop\Project_Files"

# The base name you want to use for all files
# Example: "Project_Alpha" → Project_Alpha_01.jpg
BASE_NAME = "Project_Alpha"

# Whether numbering should start at 1 or 0
START_NUMBER = 1

# ------------------------------------------------------------
# 2. MAIN RENAMING FUNCTION
# ------------------------------------------------------------

def bulk_rename():
    """
    Renames all files in the folder using a clean naming pattern.

    Example:
        Before: DCIM_001.jpg
        After:  Project_Alpha_01.jpg
    """

    # Get a list of all files in the folder
    files = os.listdir(FOLDER_PATH)

    # Sort files alphabetically so numbering is predictable
    files.sort()

    # Counter for numbering the new filenames
    counter = START_NUMBER

    # Loop through every file in the folder
    for filename in files:

        # Build the full path to the file
        old_path = os.path.join(FOLDER_PATH, filename)

        # Skip folders — we only want to rename files
        if os.path.isdir(old_path):
            continue

        # Split filename into name + extension
        # Example: "photo.jpg" → ("photo", ".jpg")
        _, extension = os.path.splitext(filename)

        # Build the new filename using an f-string
        # Example: Project_Alpha_01.jpg
        new_filename = f"{BASE_NAME}_{counter:02d}{extension}"

        # Build the full path for the new filename
        new_path = os.path.join(FOLDER_PATH, new_filename)

        # Rename the file
        os.rename(old_path, new_path)

        print(f"Renamed: {filename} → {new_filename}")

        # Increase the counter for the next file
        counter += 1

# ------------------------------------------------------------
# 3. RUN THE SCRIPT
# ------------------------------------------------------------

print("Bulk File Renamer is running...")
bulk_rename()
print("Done! All files have been renamed.")