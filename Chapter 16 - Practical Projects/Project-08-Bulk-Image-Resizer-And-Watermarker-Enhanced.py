"""
BULK IMAGE RESIZER & WATERMARKER — USER-PROMPT VERSION
------------------------------------------------------

This version asks the user for all the important settings
instead of requiring you to edit the script manually.

Great for beginners, ADHD brains, and anyone who prefers
interactive scripts over digging through code.

Before running:
pip install pillow
"""

import os
from PIL import Image, ImageDraw, ImageFont

# ------------------------------------------------------------
# 1. PROMPT USER FOR SETTINGS
# ------------------------------------------------------------

print("✨ Welcome to the Bulk Image Resizer & Watermarker!")
print("Let's gather a few settings before we begin.\n")

# Ask user where their original images are stored
INPUT_FOLDER = input("📁 Enter the path to your input folder of images: ").strip()

# Ask user where to save the processed images
OUTPUT_FOLDER = input("📁 Enter the path for the output folder: ").strip()

# Ask user if they want to use a logo
LOGO_PATH = input("🖼️ Enter the path to your logo PNG (or press Enter to skip): ").strip()

# Ask user for text watermark fallback
TEXT_WATERMARK = input("✏️ Enter text watermark (used if no logo is provided): ").strip()
if TEXT_WATERMARK == "":
    TEXT_WATERMARK = "© Your Name"

# Ask user for target width and height
print("\n📐 Let's set the final image size.")
try:
    width = int(input("   Width (default 1920): ") or "1920")
    height = int(input("   Height (default 1080): ") or "1080")
except ValueError:
    print("Invalid number entered. Using default 1920x1080.")
    width, height = 1920, 1080

TARGET_SIZE = (width, height)

# Ask user for watermark offset
try:
    OFFSET = int(input("\n📏 Watermark offset from the corner (default 20px): ") or "20")
except ValueError:
    OFFSET = 20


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

        # Bottom-right position
        position = (
            base_image.width - logo.width - OFFSET,
            base_image.height - logo.height - OFFSET
        )

        # Paste logo using transparency
        base_image.paste(logo, position, logo)

    except Exception:
        print("⚠️ Logo not found or invalid — using text watermark instead.")
        add_text_watermark(base_image, TEXT_WATERMARK)


# ------------------------------------------------------------
# 3. HELPER FUNCTION: ADD TEXT WATERMARK
# ------------------------------------------------------------

def add_text_watermark(base_image, text):
    """
    Draws a small text watermark in the bottom-right corner.
    """
    draw = ImageDraw.Draw(base_image)
    font = ImageFont.load_default()

    text_width, text_height = draw.textsize(text, font=font)

    position = (
        base_image.width - text_width - OFFSET,
        base_image.height - text_height - OFFSET
    )

    # Add shadow for readability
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

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    for filename in os.listdir(INPUT_FOLDER):
        input_path = os.path.join(INPUT_FOLDER, filename)

        if not os.path.isfile(input_path):
            continue

        try:
            img = Image.open(input_path).convert("RGBA")
        except Exception:
            print(f"Skipping non-image file: {filename}")
            continue

        img = img.resize(TARGET_SIZE, Image.LANCZOS)

        if LOGO_PATH and os.path.exists(LOGO_PATH):
            add_image_watermark(img, LOGO_PATH)
        else:
            add_text_watermark(img, TEXT_WATERMARK)

        output_path = os.path.join(OUTPUT_FOLDER, filename)
        img.save(output_path)

        print(f"✅ Processed: {filename}")


# ------------------------------------------------------------
# 5. RUN SCRIPT
# ------------------------------------------------------------

print("\n🚀 Starting batch processing...\n")
process_images()
print("\n🎉 Done! All images processed successfully.")