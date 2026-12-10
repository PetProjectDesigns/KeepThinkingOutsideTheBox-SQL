# Matrix Printer Program
# Prints each element of a 2D matrix row by row

def print_matrix(matrix):
    """Prints the matrix in a formatted grid."""
    print("\nMatrix Output:\n")
    for row in matrix:
        for element in row:
            print(element, end=" ")
        print()  # New line after each row

def get_custom_matrix():
    """Prompt user to enter a custom 3×3 matrix or use default."""
    print("Would you like to enter your own 3×3 matrix? (y/n)")
    choice = input("> ").strip().lower()

    if choice == 'y':
        matrix = []
        print("Enter 3 rows of 3 numbers each, separated by spaces:")
        for i in range(3):
            try:
                row_input = input(f"Row {i + 1}: ")
                row = [int(x) for x in row_input.strip().split()]
                if len(row) != 3:
                    raise ValueError
                matrix.append(row)
            except ValueError:
                print("Invalid row. Using default matrix instead.")
                return [
                    [1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]
                ]
        return matrix
    else:
        return [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]

def main():
    print("Welcome to the Matrix Printer Program!")
    matrix = get_custom_matrix()
    print_matrix(matrix)

if __name__ == "__main__":
    main()