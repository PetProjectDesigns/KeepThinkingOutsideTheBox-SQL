# Writing to a file
# "w" stands for "write" mode. Warning: This clears the file if it already exists!
file = open("example.txt", "w")
file.write("Hello, World!\n")
file.write("This is a new line.\n")
file.close()

# Reading from a file
# "r" stands for "read" mode.
file = open("example.txt", "r")
content = file.read()
print(content) 
file.close()