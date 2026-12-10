# 1. First, let's create a file so there is something to read
# "w" mode creates the file if it doesn't exist
with open("example.txt", "w") as file:
    file.write("Hello! This is a test file.\n")
    file.write("Python makes reading files very easy.")

print("--- File created successfully! ---\n")

# 2. Now, the part you asked for: Reading the file
# Using 'with' is best practice because it closes the file automatically
with open("example.txt", "r") as file:
    # .read() grabs everything in the file as one big string
    content = file.read()
    
    # Print the content to the console
    print("Content of the file:")
    print(content)