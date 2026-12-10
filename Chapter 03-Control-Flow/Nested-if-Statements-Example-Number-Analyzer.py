# Number Analyzer Program
# Determines if a number is positive/negative/zero and whether it's even or odd

def analyze_number(num):
    """Analyze the number and return its properties."""
    if num > 0:
        print("The number is positive.")
        if num % 2 == 0:
            print("The number is even.")
        else:
            print("The number is odd.")
    elif num == 0:
        print("The number is zero.")
    else:
        print("The number is negative.")
        if num % 2 == 0:
            print("The number is even.")
        else:
            print("The number is odd.")

def main():
    print("Welcome to the Number Analyzer!")
    try:
        user_input = input("Please enter an integer: ")
        num = int(user_input)
        analyze_number(num)
    except ValueError:
        print("Invalid input. Please enter a valid integer.")

if __name__ == "__main__":
    main()