"""
Chuck Norris Joke REST API Integration Tool
-------------------------------------------

This script connects to the "api.chucknorris.io" REST API and fetches
a random Chuck Norris joke, then formats it into a clean, readable
"Daily Chuck Norris Briefing."

Why this project matters:
- Shows you can call a REST API with no authentication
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

API_URL = "https://api.chucknorris.io/jokes/random"

# ------------------------------------------------------------
# 2. FUNCTION: FETCH A RANDOM CHUCK NORRIS JOKE
# ------------------------------------------------------------

def fetch_chuck_joke():
    """
    Sends a GET request to the Chuck Norris API and returns the JSON response.

    Steps:
    - Send the request using requests.get()
    - Convert the response to JSON
    - Handle errors gracefully
    """

    try:
        response = requests.get(API_URL)
        response.raise_for_status()  # Raises an error for 4xx/5xx responses
        return response.json()

    except requests.exceptions.RequestException as e:
        print("ERROR: Could not fetch Chuck Norris joke.")
        print("Reason:", e)
        return None


# ------------------------------------------------------------
# 3. FUNCTION: FORMAT THE DAILY CHUCK NORRIS BRIEFING
# ------------------------------------------------------------

def format_briefing(data):
    """
    Takes the JSON data from the API and formats it into a readable report.

    Steps:
    - Extract the joke text
    - Build a friendly text report
    """

    joke = data.get("value", "No joke found. Chuck Norris must be busy.")

    report = f"""
    🥋 DAILY CHUCK NORRIS BRIEFING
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
    - Fetch Chuck Norris joke
    - Format the report
    - Print it (or email it later)
    """

    data = fetch_chuck_joke()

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