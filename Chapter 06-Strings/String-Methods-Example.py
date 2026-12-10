# ----------------- String Method Demonstration -----------------

def demonstrate_string_methods(text):
    print("Original text:")
    print(text)
    print("\nApplying string methods:\n")

    # Convert to uppercase
    print("1. .upper() →", text.upper())

    # Convert to lowercase
    print("2. .lower() →", text.lower())

    # Capitalize first character
    print("3. .capitalize() →", text.capitalize())

    # Replace a word
    replaced_text = text.replace("box", "universe")
    print("4. .replace('box', 'universe') →", replaced_text)

    # Split into words
    split_text = text.split()
    print("5. .split() →", split_text)

def main():
    # Original text
    text = "Keep thinking outside the box!"

    # Run demonstration
    demonstrate_string_methods(text)

if __name__ == "__main__":
    main()