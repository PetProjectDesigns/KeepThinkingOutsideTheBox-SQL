text = "Hello, Python!"

# 1. Standard Slice: [start : stop]
# It starts at 'P' (7) and stops before '!' (13)
slice1 = text[7:13]
print(slice1)  # Output: Python

# 2. Stepping: [start : stop : step]
# By using ::2, we tell Python: "Go from start to end, but jump 2 steps each time."
# It grabs 'H', skips 'e', grabs 'l', skips 'l', and so on.
slice2 = text[::2]
print(slice2)  # Output: Hlo yhn

# 3. Reversing: [start : stop : step]
# By using -1 as the step, Python walks backward through the string!
reversed_text = text[::-1]
print(reversed_text)  # Output: !nohtyP ,olleH