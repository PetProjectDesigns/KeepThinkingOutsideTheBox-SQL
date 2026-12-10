# 1. Ask the user for their email
email = input("Please enter your email address: ")

# 2. Use .replace() to remove the '@'
# We replace it with an empty string "" to effectively delete it
no_at_sign = email.replace("@", "")

# 3. Use .replace() again to remove the '.com'
clean_email = no_at_sign.replace(".com", "")

# 4. Show the result
print("Original Email:", email)
print("Stripped Email:", clean_email)