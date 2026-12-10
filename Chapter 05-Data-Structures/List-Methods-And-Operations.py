# ----------------- Define the initial list -----------------
fruits = ["apple", "banana", "cherry"]

# ----------------- Adding elements -----------------
fruits.append("orange")      # ['apple', 'banana', 'cherry', 'orange']
fruits.insert(1, "blueberry") # ['apple', 'blueberry', 'banana', 'cherry', 'orange']

# ----------------- Removing elements -----------------
fruits.remove("banana")      # ['apple', 'blueberry', 'cherry', 'orange']
popped_fruit = fruits.pop()  # Removes 'orange' and stores it in popped_fruit

# ----------------- Other list operations -----------------
length = len(fruits)         # Length is 3 (apple, blueberry, cherry)
fruits.sort()                # Sorts alphabetically: ['apple', 'blueberry', 'cherry']
fruits.reverse()             # Reverses to: ['cherry', 'blueberry', 'apple']

# ----------------- Printing -----------------
print(fruits)       # Output: ['cherry', 'blueberry', 'apple']
print(popped_fruit) # Output: orange
print(length)       # Output: 3
