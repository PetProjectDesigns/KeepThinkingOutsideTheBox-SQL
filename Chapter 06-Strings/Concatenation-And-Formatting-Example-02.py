# ----------------- Introduction Generator Program -----------------

def build_intro(name, age, hobby):
    """
    Returns a formatted introduction using both .format() and f-strings.
    """
    # Using format() method
    age_statement = "I am {} years old.".format(age)

    # Using f-string
    greeting = f"Hello, {name}!"
    hobby_statement = f"My favorite hobby is {hobby}."

    # Combine all parts
    full_intro = f"{greeting}\n{age_statement}\n{hobby_statement}"
    return full_intro

def main():
    print("Welcome to the Introduction Generator!")

    # Get user input
    name = input("Enter your name: ").strip()
    age_input = input("Enter your age: ").strip()
    hobby = input("What's your favorite hobby? ").strip()

    # Validate age input
    if not age_input.isdigit():
        print("Age must be a number.")
        return

    age = int(age_input)

    # Validate other inputs
    if not name or not hobby:
        print("Name and hobby cannot be empty.")
        return

    # Generate and display introduction
    intro = build_intro(name, age, hobby)
    print("\nYour personalized introduction:")
    print("----------------------------------")
    print(intro)

if __name__ == "__main__":
    main()