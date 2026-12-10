import csv

# Sample product data
products = [
    ["ID", "Name", "Price", "Quantity"],
    [1, "Laptop", 999.99, 10],
    [2, "Headphones", 199.99, 50],
    [3, "Mouse", 49.99, 100]
]

# Write to CSV file
with open("inventory.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(products)

print(" Product inventory written to inventory.csv")
