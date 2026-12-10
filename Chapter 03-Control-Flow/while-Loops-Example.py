# Simple Counter Program
# Counts from 0 up to a specified limit using a while loop

def run_counter(limit=5):
    """Print numbers from 0 up to (but not including) the limit."""
    print(f"\nCounting from 0 to {limit - 1}:\n")
    count = 0
    while count < limit:
        print(count)
        count += 1

def get_limit_from_user():
    """Prompt user for a custom count limit or use default."""
    print("Would you like to set a custom count limit? (y/n)")
    choice = input("> ").strip().lower()

    if choice == 'y':
        try:
            limit = int(input("Enter a positive integer: "))
            if limit > 0:
                return limit
            else:
                print("Limit must be positive. Using default of 5.")
        except ValueError:
            print("Invalid input. Using default of 5.")
    return 5

def main():
    print("Welcome to the Simple Counter Program!")
    limit = get_limit_from_user()
    run_counter(limit)

if __name__ == "__main__":
    main()