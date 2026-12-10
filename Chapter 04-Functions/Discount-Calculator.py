# discount_calculator.py


def calculate_price(price, discount):
    """
    Calculate the total price after applying the discount.

    Parameters:
    - price (float): Original price of the item
    - discount (float): Discount rate (e.g., 0.2 for 20%)

    Returns:
    - float: Final price after discount
    """
    return price - (price * discount)


def get_float(prompt, min_value=0.0, max_value=None):
    """
    Prompt the user for a float and validate input.
    """
    while True:
        try:
            value = float(input(prompt))
            if value < min_value or (max_value is not None and value > max_value):
                print(
                    f" Value must be between {min_value} and {max_value if max_value else '∞'}."
                )
                continue
            return value
        except ValueError:
            print(" Invalid input. Please enter a numeric value.")


def main():
    """
    Main execution block.
    Gets price and discount from user and calculates final price.
    """
    print(" Welcome to the Discount Calculator!")

    # Get user input
    price = get_float("Enter the original price: $", min_value=0.01)
    discount = get_float(
        "Enter the discount rate (e.g., 0.2 for 20%): ", min_value=0.0, max_value=1.0
    )

    # Calculate final price
    final_price = calculate_price(price, discount)

    # Display result
    print(f"\n Final price after {discount*100:.0f}% discount: ${final_price:.2f}")


if __name__ == "__main__":
    main()
