# ----------------- Personal Info Manager -----------------

# Creating a dictionary to store person info
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

# Display initial info
print("Initial Profile")
print(f"Name : {person['name']}")
print(f"Age  : {person['age']}")
print(f"City : {person['city']}")
print("-" * 30)

# Update age and add a new field
person["age"] += 1  # Happy birthday!
person["occupation"] = "Software Developer"

# Display updated info
print("Updated Profile")
for key, value in person.items():
    print(f"{key.capitalize():<12}: {value}")
print("-" * 30)

# Optional: Search for a key
search_key = "city"
if search_key in person:
    print(f"{search_key.capitalize()} found: {person[search_key]}")
else:
    print(f"{search_key.capitalize()} not found.")

# Optional: Remove a field
removed = person.pop("occupation", None)
if removed:
    print(f"\nRemoved occupation: {removed}")

# Final profile
print("\nFinal Profile Snapshot")
for key, value in person.items():
    print(f"{key.capitalize():<12}: {value}")