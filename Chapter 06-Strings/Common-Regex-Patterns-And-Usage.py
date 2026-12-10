import re

text = "Contact us at support@example.com or sales@example.com."

# Find all email addresses in the text
pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b"
emails = re.findall(pattern, text)
print(emails)  # Output: ['support@example.com', 'sales@example.com']

# Replace all digits with asterisks
text_with_numbers = "My phone number is 123-456-7890."
pattern = r"\d"
replaced_text = re.sub(pattern, "*", text_with_numbers)
print(replaced_text)  # Output: My phone number is ***-***-****