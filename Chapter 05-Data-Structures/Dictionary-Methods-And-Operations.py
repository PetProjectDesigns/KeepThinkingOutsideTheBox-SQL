# ----------------- Adding elements -----------------
# Add a new key-value pair
student["major"] = "Computer Science"

# --- Removing elements ---

# Remove a key-value pair
del student["age"]

# Remove and return the value for a specific key
major = student.pop("major")


# ----------------- Other dictionary operations -----------------

# Get a list of all keys
keys = student.keys()

# Get a list of all values
values = student.values()

# Get a list of all key-value pairs
items = student.items()


# ----------------- Printing -----------------

# Output: {'name': 'Alice', 'grade': 'A'}
print(student)

# Output: Computer Science
print(major)

# Output: ['name', 'grade']
print(list(keys))

# Output: ['Alice', 'A']
print(list(values))

# Output: [('name', 'Alice'), ('grade', 'A')]
print(list(items))