"""
BULK FILE RENAMER (USER-PROMPT VERSION)
--------------------------------------

This version improves the original script by:
1. Asking the user which folder they want to clean.
2. Allowing the user to filter which file types should be renamed.

Why this helps:
- ADHD brains often avoid tasks that require hunting for folder paths.
- Prompts reduce friction and make the script feel more interactive.
- Filtering prevents accidental renaming of files you didn’t mean to touch.

Key Concepts:
- os.listdir() to see files
- os.path.splitext() to get extensions
- f-strings for clean naming patterns
- input() for user prompts
"""

import os

# ------------------------------------------------------------
# 1. USER PROMPTS
# ------------------------------------------------------------

# Ask the user for the folder they want to clean
FOLDER_PATH = input("Enter the folder path you want to clean: ").strip()

# Ask the user for the base name for the new files
BASE_NAME = input("Enter the base name for the renamed files (e.g., Project_Alpha): ").strip()

# Ask the user which file types to rename
# Example input: .jpg,.png,.jpeg
file_types_input = input("Enter the file extensions to rename (comma-separated, e.g. .jpg,.png): ").strip()

# Convert the comma-separated string into a list
FILE_TYPES = [ext.strip().lower() for ext in file_types_input.split(",")]

# Ask where numbering should start
START_NUMBER = int(input("Enter the starting number (e.g., 1): ").strip())

# ------------------------------------------------------------
# 2. MAIN RENAMING FUNCTION
# ------------------------------------------------------------

def bulk_rename():
    """
    Renames only the files that match the chosen extensions.
    """

    # Get all items in the folder
    files = os.listdir(FOLDER_PATH)

    # Sort alphabetically for predictable numbering
    files.sort()

    # Counter for numbering
    counter = START_NUMBER

    for filename in files:

        # Build full path
        old_path = os.path.join(FOLDER_PATH, filename)

        # Skip folders
        if os.path.isdir(old_path):
            continue

        # Extract the file extension
        _, extension = os.path.splitext(filename)
        extension = extension.lower()

        # Skip files that don't match the chosen types
        if extension not in FILE_TYPES:
            continue

        # Build the new filename
        new_filename = f"{BASE_NAME}_{counter:02d}{extension}"

        # Build the new full path
        new_path = os.path.join(FOLDER_PATH, new_filename)

        # Rename the file
        os.rename(old_path, new_path)

        print(f"Renamed: {filename} → {new_filename}")

        # Increment the counter
        counter += 1

# ------------------------------------------------------------
# 3. RUN THE SCRIPT
# ------------------------------------------------------------

print("\n✨ Bulk File Renamer is running...")
bulk_rename()
print("Done! All matching files have been renamed.")