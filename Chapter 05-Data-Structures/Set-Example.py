# ----------------- Fruit Basket Manager -----------------

# Creating a set of fruits
fruits = {"apple", "banana", "cherry"}

# Display initial basket
print("Initial Fruit Basket:")
print(", ".join(sorted(fruits)))
print("-" * 30)

# Add a new fruit
fruits.add("orange")
print("Added 'orange'")
print("Current Basket:", ", ".join(sorted(fruits)))

# Remove a fruit
if "banana" in fruits:
    fruits.remove("banana")
    print("Removed 'banana'")
else:
    print("'banana' not found in basket")

# Check for membership
check_fruit = "apple"
print(f"\n Is '{check_fruit}' in the basket?")
print("Yes!" if check_fruit in fruits else "No!")

# Compare with another set
tropical_fruits = {"mango", "papaya", "orange", "apple"}
print("\nTropical Fruits:", ", ".join(sorted(tropical_fruits)))

# Set operations
print("\nShared Fruits (Intersection):")
print(", ".join(sorted(fruits & tropical_fruits)))

print("\nAll Fruits (Union):")
print(", ".join(sorted(fruits | tropical_fruits)))

print("\nNon-Tropical Fruits (Difference):")
print(", ".join(sorted(fruits - tropical_fruits)))

# Final basket snapshot
print("\nFinal Fruit Basket:")
print(", ".join(sorted(fruits)))