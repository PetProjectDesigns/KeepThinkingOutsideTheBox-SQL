"""
NASA REST API Integration Tool
------------------------------

This script connects to NASA's APOD (Astronomy Picture of the Day) API
and generates a readable "Daily Space Briefing" report.

Why this project matters:
- Shows you can authenticate with an API (API key)
- Demonstrates JSON parsing and data extraction
- Uses the requests library to interact with REST endpoints
- Produces a formatted report (could be emailed or saved)

ADHD-friendly notes:
- Code is chunked into small labeled sections
- Predictable flow: fetch → parse → format → print
- Lots of comments explaining each step
"""

import requests
from datetime import datetime

# ------------------------------------------------------------
# 1. USER SETTINGS — CHANGE THESE TO MATCH YOUR SYSTEM
# ------------------------------------------------------------

API_KEY = "DEMO_KEY"  
# Replace with your real NASA API key from https://api.nasa.gov/

API_URL = "https://api.nasa.gov/planetary/apod"

# ------------------------------------------------------------
# 2. FUNCTION: FETCH NASA APOD DATA
# ------------------------------------------------------------

def fetch_apod():
    """
    Sends a GET request to NASA's APOD API and returns the JSON response.

    Steps:
    - Build the query parameters
    - Send the request using requests.get()
    - Convert the response to JSON
    - Handle errors gracefully
    """

    params = {
        "api_key": API_KEY
    }

    try:
        response = requests.get(API_URL, params=params)
        response.raise_for_status()  # Raises an error for 4xx/5xx responses
        return response.json()

    except requests.exceptions.RequestException as e:
        print("ERROR: Could not fetch NASA APOD data.")
        print("Reason:", e)
        return None


# ------------------------------------------------------------
# 3. FUNCTION: FORMAT THE DAILY SPACE BRIEFING
# ------------------------------------------------------------

def format_briefing(data):
    """
    Takes the JSON data from NASA and formats it into a readable report.

    Steps:
    - Extract title, explanation, date, and image URL
    - Build a friendly text report
    """

    title = data.get("title", "Unknown Title")
    date = data.get("date", "Unknown Date")
    explanation = data.get("explanation", "No explanation available.")
    image_url = data.get("url", "No image URL provided.")

    report = f"""
    🚀 DAILY SPACE BRIEFING — NASA APOD
    ---------------------------------------
    📅 Date: {date}
    🌌 Title: {title}

    🖼️ Image URL:
    {image_url}

    📖 Explanation:
    {explanation}

    Generated at: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    """

    return report


# ------------------------------------------------------------
# 4. MAIN FUNCTION: RUN THE WHOLE PROCESS
# ------------------------------------------------------------

def generate_daily_briefing():
    """
    Orchestrates the entire workflow:
    - Fetch NASA APOD data
    - Format the report
    - Print it (or email it later)
    """

    data = fetch_apod()

    if data is None:
        print("Could not generate briefing due to missing data.")
        return

    briefing = format_briefing(data)
    print(briefing)


# ------------------------------------------------------------
# 5. RUN THE SCRIPT
# ------------------------------------------------------------

if __name__ == "__main__":
    generate_daily_briefing()