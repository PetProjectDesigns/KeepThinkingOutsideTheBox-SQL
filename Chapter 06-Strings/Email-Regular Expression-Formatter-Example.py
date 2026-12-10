import re

def extract_domains(email_list):
    """
    Extracts domain names from a list of email addresses using regex.
    Returns a list of domains.
    """
    domains = []
    pattern = r"@([\w.-]+\.\w+)"  # Matches domain after '@'

    for email in email_list:
        match = re.search(pattern, email)
        if match:
            domain = match.group(1).rstrip(".")  # Remove trailing punctuation
            domains.append(domain)
        else:
            domains.append("Invalid email")

    return domains

def main():
    # Sample list of email addresses
    email_list = [
        "john.doe@example.com",
        "alice.smith@some-company.org.",
        "invalid-email@",
        "user@sub.domain.co.uk"
    ]

    # Extract domains
    domains = extract_domains(email_list)

    # Display results
    print("📦 Extracted Domains:")
    for email, domain in zip(email_list, domains):
        print(f"  - {email} → {domain}")

if __name__ == "__main__":
    main()