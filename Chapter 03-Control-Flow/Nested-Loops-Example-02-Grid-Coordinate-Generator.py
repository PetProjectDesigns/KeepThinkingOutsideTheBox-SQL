# Grid Coordinate Generator
# Prints a grid of (row, column) coordinate pairs

def generate_grid(rows=3, columns=3):
    """Generate and print a grid of (row, column) pairs."""
    print(f"\nGrid of {rows} rows × {columns} columns:\n")
    for i in range(1, rows + 1):  # Outer loop (rows)
        for j in range(1, columns + 1):  # Inner loop (columns)
            print(f"({i}, {j})", end=" ")  # Prints row-column pairs
        print()  # Moves to the next line

def get_grid_size():
    """Prompt user for custom grid size or use default."""
    print("Would you like to customize the grid size? (y/n)")
    choice = input("> ").strip().lower()

    if choice == 'y':
        try:
            rows = int(input("Enter number of rows: "))
            columns = int(input("Enter number of columns: "))
            return rows, columns
        except ValueError:
            print("Invalid input. Using default 3×3 grid.")
    return 3, 3

def main():
    print("Welcome to the Grid Coordinate Generator!")
    rows, columns = get_grid_size()
    generate_grid(rows, columns)

if __name__ == "__main__":
    main()