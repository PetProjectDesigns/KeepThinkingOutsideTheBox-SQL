import csv

# 1. Prepare your table (List of Lists)
data = [
    ["Name", "Age", "City"],
    ["Alice", 25, "New York"],
    ["Bob", 30, "San Francisco"]
]

# 2. Writing to the CSV
with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)
    print("CSV file created successfully!")

# 3. Reading from the CSV
print("\nReading CSV Content:")
with open("data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)