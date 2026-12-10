text = "Hello, Python!"

# 1. Access a single character (Index 0 is the start)
first_char = text[0]
print(first_char)  # Output: H

# 2. Access a substring (Start at index 7, stop BEFORE index 13)
# Index 7 is 'P', Index 12 is 'n'. 
# Python stops at 13, so it includes 7, 8, 9, 10, 11, and 12.
substring = text[7:13]
print(substring)   # Output: Python