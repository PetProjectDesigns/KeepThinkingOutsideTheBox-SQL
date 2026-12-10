# Grade Pass/Fail Evaluator
# Checks a list of grades and prints whether each is a pass or fail

def evaluate_grades(grades):
    """Evaluate each grade and print pass/fail status."""
    print("\nGrade Evaluation Results:")
    for grade in grades:
        status = "Pass" if grade >= 70 else "Fail"
        print(f"Grade {grade}: {status}")

def get_grades_from_user():
    """Prompt user to enter grades manually or use default list."""
    print("Would you like to enter your own grades? (y/n)")
    choice = input("> ").strip().lower()

    if choice == 'y':
        print("Enter grades separated by commas (e.g., 85,92,78):")
        raw_input = input("> ")
        try:
            grades = [int(g.strip()) for g in raw_input.split(",")]
            return grades
        except ValueError:
            print("Invalid input. Using default grades instead.")
    return [85, 92, 78, 65, 88]

def main():
    print("Welcome to the Grade Pass/Fail Evaluator!")
    grades = get_grades_from_user()
    evaluate_grades(grades)

if __name__ == "__main__":
    main()