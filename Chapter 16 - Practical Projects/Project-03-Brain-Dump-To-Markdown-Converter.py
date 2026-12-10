"""
BRAIN DUMP TO MARKDOWN CONVERTER
--------------------------------

This script takes a messy, stream-of-consciousness .txt file
and turns it into a clean, organized Markdown (.md) file.

Why this helps:
- ADHD brains often generate ideas faster than we can organize them.
- A "brain dump" lets you get everything out without structure.
- This script adds structure *after* the fact, so you don't have to.

Key Concepts:
- File I/O (reading and writing files)
- String manipulation (cleaning and formatting text)
- Timestamps for organization
"""

import datetime

# ------------------------------------------------------------
# 1. USER SETTINGS
# ------------------------------------------------------------

# Path to the raw brain dump text file
INPUT_FILE = "brain_dump.txt"

# Path to the output Markdown file
OUTPUT_FILE = "brain_dump.md"

# ------------------------------------------------------------
# 2. HELPER FUNCTION: GET CURRENT TIMESTAMP
# ------------------------------------------------------------

def get_timestamp():
    """
    Returns a formatted timestamp string.
    Example: "2026-03-10 16:45"
    """
    now = datetime.datetime.now()
    return now.strftime("%Y-%m-%d %H:%M")

# ------------------------------------------------------------
# 3. MAIN CONVERSION FUNCTION
# ------------------------------------------------------------

def convert_to_markdown():
    """
    Reads the raw .txt file line by line,
    cleans each line,
    and writes it into a Markdown file with:
    - timestamps
    - checkboxes
    - bullet formatting
    """

    # Open the input file and read all lines
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Open the output file for writing
    with open(OUTPUT_FILE, "w", encoding="utf-8") as md:
        
        # Write a header at the top of the Markdown file
        md.write("# 🧠 Brain Dump (Converted)\n")
        md.write(f"**Generated:** {get_timestamp()}\n\n")
        md.write("---\n\n")

        # Process each line from the brain dump
        for line in lines:

            # Strip whitespace (removes \n and extra spaces)
            clean_line = line.strip()

            # Skip empty lines to avoid clutter
            if clean_line == "":
                continue

            # Write the line as a Markdown checkbox item
            # Example: "- [ ] Idea goes here"
            md.write(f"- [ ] {clean_line}\n")

        # Add a footer
        md.write("\n---\n")
        md.write("_End of brain dump._\n")

# ------------------------------------------------------------
# 4. RUN THE CONVERTER
# ------------------------------------------------------------

print("✨ Converting your brain dump into Markdown...")
convert_to_markdown()
print(f"Done! Your organized file is saved as: {OUTPUT_FILE}")