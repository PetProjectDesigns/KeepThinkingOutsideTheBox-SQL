# -- Read Numbers & Calculate Average --

def read_numbers_from_file(file_name):
    """
    Reads integers from a file, one per line.
    Returns a list of numbers or prints an error message.
    """
    try:
        with open(file_name, "r") as file:
            numbers = [int(line.strip()) for line in file]
        return numbers
    except FileNotFoundError:
        print("Error: File not found.")
    except ValueError:
        print("Error: Invalid number format in file.")
    return []

def calculate_average(numbers):
    """
    Calculates the average of a list of numbers.
    Returns the average or prints an error message.
    """
    try:
        if not numbers:
            raise ValueError("The list of numbers is empty.")
        return sum(numbers) / len(numbers)
    except ZeroDivisionError:
        print("Error: Division by zero.")
    except ValueError as e:
        print("Error:", e)
    return None

def main():
    print("Reading numbers from file...")
    numbers = read_numbers_from_file("numbers.txt")

    if numbers:
        print(f"Successfully read {len(numbers)} numbers.")
        average = calculate_average(numbers)
        if average is not None:
            print(f"\nThe average is: {average:.2f}")
    else:
        print("No valid numbers found. Cannot calculate average.")

if __name__ == "__main__":
    main()