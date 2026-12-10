# -- Average Calculator --

def calculate_average(numbers):
    """
    Calculates the average of a list of numbers.
    Raises an error if the list is empty.
    """
    try:
        if not numbers:
            raise ValueError("The list of numbers is empty.")
        return sum(numbers) / len(numbers)
    except ZeroDivisionError:
        print("Error: Division by zero.")
    except ValueError as e:
        print("Error:", e)

def get_numbers_from_user():
    """
    Prompts the user to enter numbers manually.
    Returns a list of integers.
    """
    raw_input = input("Enter numbers separated by spaces: ").strip()
    try:
        return [int(num) for num in raw_input.split()]
    except ValueError:
        print("Error: Please enter only valid integers.")
        return []

def get_numbers_from_file(file_name):
    """
    Reads numbers from a file, one per line.
    Returns a list of integers.
    """
    try:
        with open(file_name, "r") as file:
            return [int(line.strip()) for line in file]
    except FileNotFoundError:
        print("Error: File not found.")
    except ValueError:
        print("Error: Invalid number format in file.")
    return []

def main():
    print("Welcome to the Average Calculator!")
    print("Choose input method:")
    print("1. Manual entry")
    print("2. Read from file")

    choice = input("Enter 1 or 2: ").strip()

    if choice == "1":
        numbers = get_numbers_from_user()
    elif choice == "2":
        file_name = input("Enter filename: ").strip()
        numbers = get_numbers_from_file(file_name)
    else:
        print("Invalid choice.")
        return

    if numbers:
        avg = calculate_average(numbers)
        if avg is not None:
            print(f"\nAverage of {len(numbers)} numbers: {avg:.2f}")
    else:
        print("No valid numbers to calculate.")

if __name__ == "__main__":
    main()