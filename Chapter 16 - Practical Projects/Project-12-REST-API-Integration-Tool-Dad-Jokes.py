"""
Dad Joke REST API Integration Tool
----------------------------------

This script connects to the "icanhazdadjoke" REST API and fetches
a random dad joke, then formats it into a clean, readable
"Daily Dad Joke Briefing."

Why this project matters:
- Shows you can call a REST API with custom headers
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
# 1. API SETTINGS — NO KEY REQUIRED!
# ------------------------------------------------------------

API_URL = "https://icanhazdadjoke.com/"

# The API requires a special header to return JSON instead of HTML
HEADERS = {
    "Accept": "application/json",
    "User-Agent": "Daily Dad Joke Python Script (Learning Project)"
}

# ------------------------------------------------------------
# 2. FUNCTION: FETCH A RANDOM DAD JOKE
# ------------------------------------------------------------

def fetch_dad_joke():
    """
    Sends a GET request to the Dad Joke API and returns the JSON response.

    Steps:
    - Send the request using requests.get()
    - Include headers so we get JSON back
    - Convert the response to JSON
    - Handle errors gracefully
    """

    try:
        response = requests.get(API_URL, headers=HEADERS)
        response.raise_for_status()  # Raises an error for 4xx/5xx responses
        return response.json()

    except requests.exceptions.RequestException as e:
        print("ERROR: Could not fetch dad joke.")
        print("Reason:", e)
        return None


# ------------------------------------------------------------
# 3. FUNCTION: FORMAT THE DAILY DAD JOKE BRIEFING
# ------------------------------------------------------------

def format_briefing(data):
    """
    Takes the JSON data from the API and formats it into a readable report.

    Steps:
    - Extract the joke text
    - Build a friendly text report
    """

    joke = data.get("joke", "No joke found. The API must be having a bad day.")

    report = f"""
    🤣 DAILY DAD JOKE BRIEFING
    ---------------------------------------
    {joke}

    Generated at: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
    """

    return report


# ------------------------------------------------------------
# 4. MAIN FUNCTION: RUN THE WHOLE PROCESS
# ------------------------------------------------------------

def generate_daily_briefing():
    """
    Orchestrates the entire workflow:
    - Fetch dad joke
    - Format the report
    - Print it (or email it later)
    """

    data = fetch_dad_joke()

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