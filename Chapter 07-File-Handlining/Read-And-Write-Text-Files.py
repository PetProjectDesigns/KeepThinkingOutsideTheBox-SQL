# Writing to a text file
with open("textfile.txt", "w") as file:
    file.write("This is a text file.\n")

# Reading from a text file
with open("textfile.txt", "r") as file:
    content = file.read()
    print(content)  # Output: This is a text file.