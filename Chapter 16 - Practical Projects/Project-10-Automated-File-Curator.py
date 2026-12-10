"""
The Automated File Curator
--------------------------

This script organizes files inside a target folder (like Downloads)
AND generates a JSON log report describing everything it did.

Why this project matters:
- Shows you can interact with the OS (os + shutil)
- Demonstrates error handling (try/except)
- Produces structured logs (JSON)
- Scales to hundreds or thousands of files
- Great resume-ready automation project

ADHD-friendly notes:
- Code is chunked into small, labeled sections
- Lots of comments explaining each step
- Predictable flow: scan → sort → log → done
"""

import os
import shutil
import json
from datetime import datetime

# ------------------------------------------------------------
# 1. USER SETTINGS — CHANGE THESE TO MATCH YOUR SYSTEM
# ------------------------------------------------------------

# Folder you want to organize
TARGET_FOLDER = r"C:\Users\YourName\Downloads"

# Where the log file should be saved
LOG_FILE = "file_curator_log.json"

# File categories based on extension
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Video": [".mp4", ".mov", ".avi", ".mkv"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".json"],
}

# ------------------------------------------------------------
# 2. HELPER FUNCTION: FIND CATEGORY FOR A FILE
# ------------------------------------------------------------

def get_category(filename):
    """
    Looks at the file extension and returns the matching category.
    If no category matches, return 'Other'.
    """
    _, ext = os.path.splitext(filename)
    ext = ext.lower()

    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category

    return "Other"


# ------------------------------------------------------------
# 3. MAIN FUNCTION: ORGANIZE FILES + LOG ACTIONS
# ------------------------------------------------------------

def curate_files():
    """
    Scans the target folder, moves files into categorized subfolders,
    and logs every action into a JSON file.
    """

    # This list will store dictionaries describing each action
    log_entries = []

    # Get a list of everything in the folder
    try:
        items = os.listdir(TARGET_FOLDER)
    except Exception as e:
        print("ERROR: Could not read the folder.")
        print("Reason:", e)
        return

    for item in items:
        item_path = os.path.join(TARGET_FOLDER, item)

        # Skip folders — we only want to move files
        if os.path.isdir(item_path):
            continue

        # Determine the category
        category = get_category(item)

        # Build the destination folder path
        destination_folder = os.path.join(TARGET_FOLDER, category)

        # Create the folder if it doesn't exist
        if not os.path.exists(destination_folder):
            os.makedirs(destination_folder)

        # Build the final destination path
        destination_path = os.path.join(destination_folder, item)

        # Try to move the file
        try:
            shutil.move(item_path, destination_path)

            # Log a successful move
            log_entries.append({
                "file": item,
                "from": item_path,
                "to": destination_path,
                "category": category,
                "status": "moved",
                "timestamp": datetime.now().isoformat()
            })

        except Exception as e:
            # Log the failure
            log_entries.append({
                "file": item,
                "from": item_path,
                "to": destination_path,
                "category": category,
                "status": "error",
                "error_message": str(e),
                "timestamp": datetime.now().isoformat()
            })

    # ------------------------------------------------------------
    # 4. SAVE THE LOG FILE
    # ------------------------------------------------------------

    try:
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            json.dump(log_entries, f, indent=4)
        print(f"Log saved to {LOG_FILE}")
    except Exception as e:
        print("ERROR: Could not save log file.")
        print("Reason:", e)

    print("File curation complete!")


# ------------------------------------------------------------
# 5. RUN THE SCRIPT
# ------------------------------------------------------------

if __name__ == "__main__":
    curate_files()