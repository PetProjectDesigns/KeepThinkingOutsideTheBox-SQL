import pandas as pd
import io
import requests
import re

def download_and_clean():
    print("--- 🌐 Universal Data Scrubber 🌐 ---")
    
    # ------------------------------------------------------------
    # 1. THE PROMPT (User Input)
    # We ask the user to paste the URL. 
    # Tip: Try a raw GitHub CSV link!
    # ------------------------------------------------------------
    url = input("Please paste the CSV File URL: ").strip()

    try:
        print(f"📥 Attempting to download from: {url}...")
        response = requests.get(url)
        
        # Check if the download actually worked (Status 200 = Success)
        response.raise_for_status() 

        # ------------------------------------------------------------
        # 2. IMPORTING THE DATA
        # We use io.StringIO to make the downloaded text "look" like a file to Pandas
        # ------------------------------------------------------------
        df = pd.read_csv(io.StringIO(response.text))
        print(f"✅ Success! Loaded {len(df)} rows of data.")

        # ------------------------------------------------------------
        # --- 🧹 THE CLEANING CIRCUIT 🧹 ---
        # ------------------------------------------------------------

        # ------------------------------------------------------------
        # A. Basic Sanitization (Names & Strings)
        # We look for columns named 'Name' or 'Client' and fix them
        # ------------------------------------------------------------
        for col in ['Name', 'Client', 'Description']:
            if col in df.columns:
                df[col] = df[col].astype(str).str.strip().str.title()

        # ------------------------------------------------------------
        # B. Smart Date Conversion
        # This loop tries to find ANY column with 'date' in the name and fix it
        # ------------------------------------------------------------
        for col in df.columns:
            if 'date' in col.lower():
                df[col] = pd.to_datetime(df[col], errors='coerce').dt.strftime('%Y-%m-%d')

        # ------------------------------------------------------------
        # C. Currency/Number Scrubbing
        # Let's clean the 'Amount' or 'Price' columns
        # ------------------------------------------------------------
        def scrub_money(val):
            if pd.isna(val): return 0.0
            # Remove everything except numbers and decimals
            cleaned = re.sub(r'[^\d.]', '', str(val))
            return float(cleaned) if cleaned else 0.0

        for col in ['Amount', 'Price', 'Total']:
            if col in df.columns:
                df[col] = df[col].apply(scrub_money)

        # ------------------------------------------------------------
        # D. Deduplication
        # ------------------------------------------------------------
        initial_len = len(df)
        df = df.drop_duplicates()
        print(f"✅ Removed {initial_len - len(df)} duplicate rows.")

        # ------------------------------------------------------------
        # 3. EXPORT
        # ------------------------------------------------------------
        output_name = "cleaned_data_export.csv"
        df.to_csv(output_name, index=False)
        print(f"\n✨ MISSION ACCOMPLISHED ✨")
        print(f"Your polished file is ready: {output_name}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Connection Error: Could not reach the URL. (Check your link!)")
    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    download_and_clean()
