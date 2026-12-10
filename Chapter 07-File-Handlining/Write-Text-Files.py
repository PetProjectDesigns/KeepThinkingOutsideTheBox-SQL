# 1. Open the file in 'w' (write) mode
# The 'with' statement ensures the file closes automatically
with open("example.txt", "w") as file:
    # 2. Write the new content to the file
    file.write("New content.")

print("File 'example.txt' has been created and updated!")

# 3. Optional: Let's read it back to prove it worked
with open("example.txt", "r") as file:
    saved_data = file.read()
    print(f"Confirmed content: {saved_data}")