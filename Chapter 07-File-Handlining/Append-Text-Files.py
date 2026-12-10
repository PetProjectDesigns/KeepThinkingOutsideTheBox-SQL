# 1. Open the file in 'a' (append) mode
# If the file doesn't exist, Python will create it.
# If it does exist, it adds to the bottom.
with open("example.txt", "a") as file:
    # Adding a newline (\n) helps keep the content on separate lines
    file.write("\nAdditional content.")

print("New content has been appended to 'example.txt'!")

# 2. Let's read the whole file to see the result
print("-" * 20)
print("Current File Contents:")
with open("example.txt", "r") as file:
    print(file.read())