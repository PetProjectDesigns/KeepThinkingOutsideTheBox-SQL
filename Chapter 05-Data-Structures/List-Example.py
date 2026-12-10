# ----------------- Student Grades Report -----------------

# Lists of students and their corresponding grades
students = ["Alice", "Bob", "Charlie"]
grades = [85, 92, 78]

# Pair students with their grades using zip
student_data = list(zip(students, grades))

# Print each student's name and grade
print("Student Grades:")
for name, grade in student_data:
    print(f"{name}: {grade}")

# Calculate and display the average grade
average = sum(grades) / len(grades)
print(f"\nClass Average: {average:.2f}")

# Optional: Highlight top performer
top_index = grades.index(max(grades))
print(f"Top Performer: {students[top_index]} with {grades[top_index]} points")