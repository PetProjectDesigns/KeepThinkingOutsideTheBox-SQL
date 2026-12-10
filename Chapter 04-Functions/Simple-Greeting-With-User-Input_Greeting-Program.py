# greeting_program.py

def greet(name):
    """
    Prints a personalized greeting.
    """
    print(f"Hello, {name}!")

def main():
    """
    Main execution block.
    Prompts user for their name and greets them.
    """
    print("👋 Welcome to the Greeting Program!")
    
    # Ask for user input
    name = input("Please enter your name: ").strip()

    # Use default if input is empty
    if not name:
        print("No name entered. Using default...")
        name = "Friend"

    # Call the greet function
    greet(name)

# Ensures the script runs only when executed directly
if __name__ == "__main__":
    main()