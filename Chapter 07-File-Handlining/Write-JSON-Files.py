import json

# Dictionary of product details
product_details = {
    "1": {"name": "Laptop", "price": 999.99, "quantity": 10},
    "2": {"name": "Headphones", "price": 199.99, "quantity": 50},
    "3": {"name": "Mouse", "price": 49.99, "quantity": 100}
}

# Added spaces: 'with open' and 'as file'
with open("product_details.json", "w") as file:
    # This takes your dictionary and saves it as a JSON file
    json.dump(product_details, file, indent=4)

print("Product details saved to product_details.json")