# Age Classification Program
# Determines if a person is a minor, adult, or senior based on their age

def classify_age(age):
    """Classify the age into categories."""
    if age < 18:
        return "You are a minor."
    elif 18 <= age < 65:
        return "You are an adult."
    else:
        return "You are a senior."

def main():
    print("Welcome to the Age Classifier!")
    try:
        age_input = input("Please enter your age: ")
        age = int(age_input)

        if age < 0:
            print("Age cannot be negative. Please enter a valid age.")
        else:
            result = classify_age(age)
            print(result)

    except ValueError:
        print("Invalid input. Please enter a numeric age.")

if __name__ == "__main__":
    main()