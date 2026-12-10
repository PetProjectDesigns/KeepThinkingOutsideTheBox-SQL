# ----------------- Name Formatter Program -----------------

def format_full_name(first_name, last_name):
    """
    Concatenates first and last name with a space and returns the formatted full name.
    """
    full_name = first_name + " " + last_name
    return full_name.title()  # Capitalizes each part of the name

def main():
    print("Welcome to the Name Formatter!")

    # Get user input
    first_name = input("Enter your first name: ").strip()
    last_name = input("Enter your last name: ").strip()

    # Validate input
    if not first_name or not last_name:
        print("Both first and last names are required.")
        return

    # Format and display full name
    full_name = format_full_name(first_name, last_name)
    print(f"\nYour formatted full name is: {full_name}")

    # Optional: Display in uppercase
    print(f"Uppercase version: {full_name.upper()}")

if __name__ == "__main__":
    main()