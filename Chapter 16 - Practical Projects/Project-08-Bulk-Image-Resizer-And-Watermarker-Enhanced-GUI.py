"""
TKINTER BULK IMAGE RESIZER & WATERMARKER
----------------------------------------

This GUI version is perfect for beginners and ADHD-friendly learners.
It removes the need to edit code and replaces it with buttons, dropdowns,
and clear labels.

Features:
- Select input folder
- Select output folder
- Choose logo or text watermark
- Choose output size (including upscale options)
- Optional thumbnail creation
- Batch processing with progress messages

Before running:
pip install pillow
"""

import os
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageDraw, ImageFont

# ------------------------------------------------------------
# 1. IMAGE PROCESSING FUNCTIONS
# ------------------------------------------------------------

def add_image_watermark(base_image, logo_path, offset):
    """Adds a small transparent logo to the bottom-right corner."""
    try:
        logo = Image.open(logo_path).convert("RGBA")

        # Resize logo relative to image width
        logo_width = base_image.width // 8
        ratio = logo_width / logo.width
        logo_height = int(logo.height * ratio)
        logo = logo.resize((logo_width, logo_height), Image.LANCZOS)

        # Position bottom-right
        position = (
            base_image.width - logo.width - offset,
            base_image.height - logo.height - offset
        )

        base_image.paste(logo, position, logo)

    except Exception:
        print("Logo missing or invalid — using text watermark instead.")
        add_text_watermark(base_image, "© Your Name", offset)


def add_text_watermark(base_image, text, offset):
    """Adds a text watermark to the bottom-right corner."""
    draw = ImageDraw.Draw(base_image)
    font = ImageFont.load_default()

    text_width, text_height = draw.textsize(text, font=font)

    position = (
        base_image.width - text_width - offset,
        base_image.height - text_height - offset
    )

    # Shadow + text
    draw.text((position[0] + 1, position[1] + 1), text, font=font, fill="black")
    draw.text(position, text, font=font, fill="white")


def process_images():
    """Main batch processing function triggered by the GUI button."""

    input_folder = input_path_var.get()
    output_folder = output_path_var.get()
    logo_path = logo_path_var.get()
    text_watermark = text_var.get()
    offset = int(offset_var.get())

    # Output size selection
    size_choice = size_var.get()
    if size_choice == "1920 x 1080":
        target_size = (1920, 1080)
    elif size_choice == "2560 x 1440":
        target_size = (2560, 1440)
    elif size_choice == "3840 x 2160 (4K)":
        target_size = (3840, 2160)
    elif size_choice == "Keep original size":
        target_size = None
    else:
        target_size = (1920, 1080)

    # Thumbnail option
    make_thumbs = thumb_var.get()
    thumb_size = (300, 300)

    if not os.path.isdir(input_folder):
        messagebox.showerror("Error", "Input folder is invalid.")
        return

    os.makedirs(output_folder, exist_ok=True)

    for filename in os.listdir(input_folder):
        input_path = os.path.join(input_folder, filename)

        if not os.path.isfile(input_path):
            continue

        try:
            img = Image.open(input_path).convert("RGBA")
        except Exception:
            print(f"Skipping non-image file: {filename}")
            continue

        # Resize if needed
        if target_size:
            img = img.resize(target_size, Image.LANCZOS)

        # Watermark
        if logo_path and os.path.exists(logo_path):
            add_image_watermark(img, logo_path, offset)
        else:
            add_text_watermark(img, text_watermark, offset)

        # Save processed image
        output_path = os.path.join(output_folder, filename)
        img.save(output_path)

        # Optional thumbnail
        if make_thumbs:
            thumb = img.copy()
            thumb.thumbnail(thumb_size)
            thumb.save(os.path.join(output_folder, f"thumb_{filename}"))

        print(f"Processed: {filename}")

    messagebox.showinfo("Done", "All images processed successfully!")


# ------------------------------------------------------------
# 2. TKINTER GUI SETUP
# ------------------------------------------------------------

root = Tk()
root.title("Bulk Image Resizer & Watermarker")
root.geometry("550x500")

# Variables
input_path_var = StringVar()
output_path_var = StringVar()
logo_path_var = StringVar()
text_var = StringVar(value="© Your Name")
offset_var = StringVar(value="20")

size_var = StringVar(value="1920 x 1080")
thumb_var = BooleanVar(value=False)

# ------------------------------------------------------------
# 3. GUI LAYOUT
# ------------------------------------------------------------

Label(root, text="Bulk Image Resizer & Watermarker", font=("Arial", 16, "bold")).pack(pady=10)

# Input folder
def choose_input():
    folder = filedialog.askdirectory()
    input_path_var.set(folder)

Button(root, text="Select Input Folder", command=choose_input).pack()
Entry(root, textvariable=input_path_var, width=60).pack(pady=5)

# Output folder
def choose_output():
    folder = filedialog.askdirectory()
    output_path_var.set(folder)

Button(root, text="Select Output Folder", command=choose_output).pack()
Entry(root, textvariable=output_path_var, width=60).pack(pady=5)

# Logo file
def choose_logo():
    file = filedialog.askopenfilename(filetypes=[("PNG Files", "*.png")])
    logo_path_var.set(file)

Button(root, text="Select Logo (PNG)", command=choose_logo).pack()
Entry(root, textvariable=logo_path_var, width=60).pack(pady=5)

# Text watermark
Label(root, text="Text Watermark (fallback):").pack()
Entry(root, textvariable=text_var, width=40).pack(pady=5)

# Offset
Label(root, text="Watermark Offset (px):").pack()
Entry(root, textvariable=offset_var, width=10).pack(pady=5)

# Output size dropdown
Label(root, text="Output Size:").pack()
sizes = ["1920 x 1080", "2560 x 1440", "3840 x 2160 (4K)", "Keep original size"]
OptionMenu(root, size_var, *sizes).pack(pady=5)

# Thumbnail option
Checkbutton(root, text="Create Thumbnails (300x300)", variable=thumb_var).pack(pady=5)

# Process button
Button(root, text="Start Processing", command=process_images, bg="green", fg="white").pack(pady=20)

root.mainloop()