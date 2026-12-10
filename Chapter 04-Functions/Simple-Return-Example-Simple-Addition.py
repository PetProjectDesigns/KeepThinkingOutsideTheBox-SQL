# simple_addition.py

def add(a, b):
    """
    Returns the sum of two numbers.
    """
    return a + b

def get_number(prompt):
    """
    Prompts the user for a number and validates input.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("⚠️ Invalid input. Please enter a numeric value.")

def main():
    """
    Main execution block.
    Gets two numbers from the user and prints their sum.
    """
    print("🧮 Welcome to the Simple Adder Program!")

    # Get user input
    num1 = get_number("Enter the first number: ")
    num2 = get_number("Enter the second number: ")

    # Perform addition
    result = add(num1, num2)

    # Display result
    print(f"\n✅ The sum of {num1} and {num2} is: {result}")

# Ensures the script runs only when executed directly
if __name__ == "__main__":
    main()