# ----------------- String Slicing Explorer -----------------

def explore_string_slices(text):
    print("Original Text:")
    print(text)
    print("-" * 30)

    # Access a single character
    first_char = text[0]
    print(f"1. First character {first_char}")  # Output: H

    # Access a substring
    substring = text[7:13]
    print(f"2. Substring [7:13]{substring}")  # Output: Python

    # Slice with start and end positions
    slice1 = text[7:13]
    print(f"3. Slice [7:13] {slice1}")  # Output: Python

    # Slice with step
    slice2 = text[::2]
    print(f"4. Slice with step [::2] {slice2}")  # Output: Hlo yhn

    # Reverse the string
    reversed_text = text[::-1]
    print(f"5. Reversed string [::-1] {reversed_text}")  # Output: !nohtyP ,olleH

def main():
    # Define the text to explore
    text = "Hello, Python!"

    # Run the slicing demo
    explore_string_slices(text)

if __name__ == "__main__":
    main()