def strip_email_parts(email):
    # Remove everything from '@' onward
    if '@' in email:
        email = email.split('@')[0]

    # Remove '.com' if present
    email = email.replace('.com', '')

    return email

def main():
    # Ask the user for an email address
    user_input = input("Enter your email address: ")

    # Strip unwanted parts
    stripped = strip_email_parts(user_input)

    # Show result
    print(f"Stripped result: {stripped}")

if __name__ == "__main__":
    main()