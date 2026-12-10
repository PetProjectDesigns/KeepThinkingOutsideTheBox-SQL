"""
Markdown-to-HTML Documentation Engine
-------------------------------------

This script takes a folder full of Markdown (.md) files and converts them
into a simple HTML documentation website with:

- A navigation sidebar
- Clean semantic HTML5 structure
- A shared CSS style
- Automatic linking between pages

Why this project matters:
- Shows you can work with Markdown libraries (markdown2)
- Demonstrates template logic and string manipulation
- Builds a real documentation generator (portfolio gold)
- Great for ADHD learners: predictable flow, chunked steps, clear output
"""

import os
import markdown2  # Converts Markdown → HTML
from datetime import datetime

# ------------------------------------------------------------
# 1. USER SETTINGS — CHANGE THESE TO MATCH YOUR SYSTEM
# ------------------------------------------------------------

INPUT_FOLDER = r"C:\Users\YourName\Notes"     # Folder containing .md files
OUTPUT_FOLDER = r"C:\Users\YourName\DocsSite" # Where the HTML site will be generated

SITE_TITLE = "My Documentation Site"

# ------------------------------------------------------------
# 2. HTML TEMPLATE — BASIC SEMANTIC LAYOUT
# ------------------------------------------------------------

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>{title}</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 0;
            display: flex;
        }}
        nav {{
            width: 250px;
            background: #f4f4f4;
            padding: 20px;
            height: 100vh;
            overflow-y: auto;
            border-right: 1px solid #ddd;
        }}
        nav a {{
            display: block;
            margin-bottom: 10px;
            text-decoration: none;
            color: #333;
        }}
        nav a:hover {{
            color: #0078d4;
        }}
        main {{
            padding: 30px;
            flex-grow: 1;
        }}
        h1 {{
            margin-top: 0;
        }}
    </style>
</head>
<body>
    <nav>
        <h2>{site_title}</h2>
        {nav_links}
    </nav>

    <main>
        {content}
    </main>
</body>
</html>
"""

# ------------------------------------------------------------
# 3. HELPER: BUILD NAVIGATION MENU
# ------------------------------------------------------------

def build_navigation(file_list):
    """
    Takes a list of Markdown filenames and turns them into
    clickable HTML links for the sidebar navigation.
    """
    links = []
    for filename in file_list:
        html_name = filename.replace(".md", ".html")
        links.append(f'<a href="{html_name}">{filename}</a>')
    return "\n".join(links)


# ------------------------------------------------------------
# 4. MAIN FUNCTION: CONVERT ALL MARKDOWN FILES
# ------------------------------------------------------------

def generate_site():
    """
    Converts every Markdown file in INPUT_FOLDER into an HTML page
    inside OUTPUT_FOLDER, using a shared template and navigation menu.
    """

    # Make sure the output folder exists
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)

    # Get all Markdown files
    md_files = [f for f in os.listdir(INPUT_FOLDER) if f.endswith(".md")]

    # Build navigation menu once
    nav_html = build_navigation(md_files)

    # Loop through each Markdown file
    for md_file in md_files:
        input_path = os.path.join(INPUT_FOLDER, md_file)
        output_filename = md_file.replace(".md", ".html")
        output_path = os.path.join(OUTPUT_FOLDER, output_filename)

        # Read the Markdown file
        with open(input_path, "r", encoding="utf-8") as f:
            markdown_text = f.read()

        # Convert Markdown → HTML
        html_content = markdown2.markdown(markdown_text)

        # Insert content into the HTML template
        final_html = HTML_TEMPLATE.format(
            title=md_file.replace(".md", ""),
            site_title=SITE_TITLE,
            nav_links=nav_html,
            content=html_content
        )

        # Save the HTML file
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(final_html)

        print(f"Converted: {md_file} → {output_filename}")

    print("\nDocumentation site generated successfully!")


# ------------------------------------------------------------
# 5. RUN THE SCRIPT
# ------------------------------------------------------------

if __name__ == "__main__":
    generate_site()