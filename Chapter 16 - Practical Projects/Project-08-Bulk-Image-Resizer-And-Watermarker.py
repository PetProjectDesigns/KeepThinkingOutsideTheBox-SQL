"""
BULK IMAGE RESIZER & WATERMARKER
--------------------------------

This script takes a folder full of images, resizes them to 1920x1080,
and adds a small watermark (either an image logo or text).

Why this helps:
- Websites and portfolios often require specific image sizes.
- Doing this manually for 20+ images is exhausting.
- Batch processing = one command, many results.
- ADHD-friendly: removes repetitive micro-tasks that drain focus.

Key Library:
- Pillow (PIL): for opening, resizing, and editing images.

Before running:
pip install pillow
"""

import os
from PIL import Image, ImageDraw, ImageFont

# ------------------------------------------------------------
# 1. USER SETTINGS (EDIT THESE)
# ------------------------------------------------------------

# Folder containing your original high-res images
INPUT_FOLDER = r"C:\Users\YourName\Desktop\HighRes_Images"

# Folder where resized + watermarked images will be saved
OUTPUT_FOLDER = r"C:\Users\YourName\Desktop\Processed_Images"

# Optional: Path to a small transparent PNG logo (leave "" to use text instead)
LOGO_PATH = r"C:\Users\YourName\Desktop\logo.png"

# Text watermark fallback (used if LOGO_PATH is empty or file not found)
TEXT_WATERMARK = "© Your Name"

# Target size for all images
TARGET_SIZE = (1920, 1080)

# Watermark position offset (distance from the corner)
OFFSET = 20  # pixels


# ------------------------------------------------------------
# 2. HELPER FUNCTION: ADD IMAGE WATERMARK
# ------------------------------------------------------------

def add_image_watermark(base_image, logo_path):
    """
    Places a small transparent logo in the bottom-right corner.
    """
    try:
        logo = Image.open(logo_path).convert("RGBA")

        # Resize logo to be small relative to the image width
        logo_width = base_image.width // 8
        logo_ratio = logo_width / logo.width
        logo_height = int(logo.height * logo_ratio)
        logo = logo.resize((logo_width, logo_height), Image.LANCZOS)

        # Calculate position (bottom-right corner)
        position = (
            base_image.width - logo.width - OFFSET,
            base_image.height - logo.height - OFFSET
        )

        # Paste logo using its alpha channel for transparency
        base_image.paste(logo, position, logo)

    except FileNotFoundError:
        print("Logo not found — falling back to text watermark.")
        add_text_watermark(base_image, TEXT_WATERMARK)


# ------------------------------------------------------------
# 3. HELPER FUNCTION: ADD TEXT WATERMARK
# ------------------------------------------------------------

def add_text_watermark(base_image, text):
    """
    Draws a small text watermark in the bottom-right corner.
    """
    draw = ImageDraw.Draw(base_image)

    # Choose a simple font (Pillow's default)
    font = ImageFont.load_default()

    # Measure text size
    text_width, text_height = draw.textsize(text, font=font)

    # Position in bottom-right corner
    position = (
        base_image.width - text_width - OFFSET,
        base_image.height - text_height - OFFSET
    )

    # Draw text with slight shadow for readability
    draw.text((position[0] + 1, position[1] + 1), text, font=font, fill="black")
    draw.text(position, text, font=font, fill="white")


# ------------------------------------------------------------
# 4. MAIN PROCESSING FUNCTION
# ------------------------------------------------------------

def process_images():
    """
    Loops through the input folder, resizes images, adds watermark,
    and saves them to the output folder.
    """

    # Create output folder if it doesn't exist
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    # Loop through every file in the input folder
    for filename in os.listdir(INPUT_FOLDER):

        # Build full file path
        input_path = os.path.join(INPUT_FOLDER, filename)

        # Skip folders or non-image files
        if not os.path.isfile(input_path):
            continue

        # Try opening the image
        try:
            img = Image.open(input_path).convert("RGBA")
        except Exception:
            print(f"Skipping non-image file: {filename}")
            continue

        # Resize image to target size
        img = img.resize(TARGET_SIZE, Image.LANCZOS)

        # Add watermark (image or text)
        if LOGO_PATH and os.path.exists(LOGO_PATH):
            add_image_watermark(img, LOGO_PATH)
        else:
            add_text_watermark(img, TEXT_WATERMARK)

        # Save output
        output_path = os.path.join(OUTPUT_FOLDER, filename)
        img.save(output_path)

        print(f"Processed: {filename}")


# ------------------------------------------------------------
# 5. RUN SCRIPT
# ------------------------------------------------------------

print("Bulk Image Resizer & Watermarker is running...")
process_images()
print("Done! All images processed successfully.")