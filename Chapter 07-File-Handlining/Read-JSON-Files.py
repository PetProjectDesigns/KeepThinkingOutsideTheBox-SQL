import json

# 1. Open the file with spaces: 'with open' and 'as file'
# Note: You must have 'product_details.json' in your folder for this to work!
try:
    with open("product_details.json", "r") as file:
        # Load the JSON data back into a Python dictionary
        product_details = json.load(file)

    # 2. Loop through the dictionary with spaces: 'for ... in ...'
    for product_id, info in product_details.items():
        print(f"ID: {product_id}")
        print(f"  Name:     {info['name']}")
        print(f"  Price:    ${info['price']}")
        print(f"  Quantity: {info['quantity']}")
        print("-" * 30)

except FileNotFoundError:
    print("Error: 'product_details.json' not found. Please run your 'write' script first!")