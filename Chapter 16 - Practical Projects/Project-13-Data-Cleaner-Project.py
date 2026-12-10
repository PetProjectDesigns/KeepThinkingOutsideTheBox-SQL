import pandas as pd
import numpy as np
import re
from datetime import datetime

def clean_the_chaos(input_file, output_file):
    print("--- 🛠️ Starting the Deep Clean 🛠️ ---")
    
    # ------------------------------------------------------------
    # 1. LOAD THE DATA
    # We use pandas to read the messy CSV
    # ------------------------------------------------------------
    df = pd.read_csv(input_file)
    print(f"Initially loaded {len(df)} rows.")


    # ------------------------------------------------------------
    # 2. STRING TRIMMING & CAPITALIZATION (The "Tidying Up" Phase)
    # Fixes: "  jOHN sCOtt " -> "John Scott"
    # .str.strip() removes invisible spaces at the ends
    # .str.title() makes it Proper Case
    # ------------------------------------------------------------
    df['Name'] = df['Name'].str.strip().str.title()
    print("✅ Names trimmed and capitalized.")


    # ------------------------------------------------------------
    # 3. DATE STANDARDIZATION (The "Time Machine" Phase)
    # ADHD Tip: Dates are hard. pd.to_datetime is a magic wand that 
    # guesses the format so you don't have to.
    # ------------------------------------------------------------
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce').dt.strftime('%Y-%m-%d')
    print("✅ Dates converted to YYYY-MM-DD.")


    # ------------------------------------------------------------
    # 4. CURRENCY TO NUMBERS (The "Money" Phase)
    # Fixes: "$1,200.50" -> 1200.50 (A number Python can actually calculate)
    # ------------------------------------------------------------
    def clean_currency(value):
        if isinstance(value, str):
            # Regex: Remove everything that isn't a digit or a decimal point
            clean_val = re.sub(r'[^\d.]', '', value)
            return float(clean_val) if clean_val else 0.0
        return value

    df['Amount'] = df['Amount'].apply(clean_currency)
    print("✅ Currency converted to float numbers.")


    # ------------------------------------------------------------
    # 5. HANDLING MISSING DATA (The "Filling the Gaps" Phase)
    # Instead of deleting rows, we fill empty Amounts with the Average (Mean)
    # This keeps our data 'statistically' useful.
    # ------------------------------------------------------------
    avg_amount = df['Amount'].mean()
    df['Amount'] = df['Amount'].fillna(avg_amount)
    
    # ------------------------------------------------------------
    # For missing Emails, we'll put a placeholder
    # ------------------------------------------------------------
    df['Email'] = df['Email'].fillna('REVIEW_REQUIRED@example.com')
    print("✅ Missing values imputed.")


    # ------------------------------------------------------------
    # 6. DEDUPLICATION (The "Anti-Clutter" Phase)
    # If the same Email appears twice, keep only the first one.
    # ------------------------------------------------------------
    initial_count = len(df)
    df = df.drop_duplicates(subset=['Email'], keep='first')
    print(f"✅ Removed {initial_count - len(df)} duplicate entries.")


    # ------------------------------------------------------------
    # 7. SAVE THE CLEAN OUTPUT
    # ------------------------------------------------------------
    df.to_csv(output_file, index=False)
    print(f"--- ✨ Clean Data Saved to: {output_file} ✨ ---")

# ------------------------------------------------------------
# --- LET'S TEST IT ---
# (We'll create a tiny messy dataset right here in the code for demonstarttion purposes)
# ------------------------------------------------------------
if __name__ == "__main__":
    # Creating a messy CSV on the fly for testing
    test_data = {
        'Name': ['  jOHN sCOtt ', 'ALICE smith', 'ALICE smith', 'Bob '],
        'Date': ['01/02/2024', 'Feb 1st, 2024', '2024-02-01', 'NaN'],
        'Amount': ['$1,200', '500.00', '500.00', None],
        'Email': ['john@test.com', 'alice@test.com', 'alice@test.com', None]
    }
    
    pd.DataFrame(test_data).to_csv('messy_ledger.csv', index=False)
    
    # ------------------------------------------------------------
    # Run the cleaner
    # ------------------------------------------------------------
    clean_the_chaos('messy_ledger.csv', 'polished_ledger.csv')