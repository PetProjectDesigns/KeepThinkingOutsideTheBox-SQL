# -- Number File Reader --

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

def display_statistics(numbers):
    """
    Displays basic statistics for a list of numbers.
    """
    print("\nNumber Statistics:")
    print(f"Total numbers : {len(numbers)}")
    print(f"Sum           : {sum(numbers)}")
    print(f"Average       : {sum(numbers) / len(numbers):.2f}")
    print(f"Maximum       : {max(numbers)}")
    print(f"Minimum       : {min(numbers)}")

def main():
    print("Welcome to the Number File Reader!")
    
    # Ask user for filename
    file_name = input("Enter the name of the file containing numbers: ").strip()

    # Read numbers from file
    numbers = read_numbers_from_file(file_name)

    # If successful, display stats
    if numbers:
        print("\nNumbers loaded successfully:")
        print(numbers)
        display_statistics(numbers)

if __name__ == "__main__":
    main()