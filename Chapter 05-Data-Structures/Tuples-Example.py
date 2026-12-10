# ----------------- Student Information Viewer -----------------

# Define student data using tuples
student1 = ("Alice", 20, "Computer Science")
student2 = ("Bob", 22, "Mathematics")

# Store students in a list for easy iteration
students = [student1, student2]

# Print header
print("Student Directory\n")

# Loop through each student and unpack their data
for name, age, major in students:
    print(f"Name : {name}")
    print(f"Age  : {age}")
    print(f"Major: {major}")
    print("-" * 20)

# Optional: Count total students
print(f"\nTotal Students: {len(students)}")