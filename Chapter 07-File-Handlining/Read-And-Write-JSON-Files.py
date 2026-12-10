import json

# 1. Prepare your data (A Dictionary)
data = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

# 2. Writing to the JSON file
with open("data.json", "w") as file:
    # indent=4 makes it look nice and organized
    json.dump(data, file, indent=4)
    print("JSON file created successfully!")

# 3. Reading from the JSON file
print("\nReading JSON Content:")
with open("data.json", "r") as file:
    loaded_data = json.load(file)
    print(loaded_data)