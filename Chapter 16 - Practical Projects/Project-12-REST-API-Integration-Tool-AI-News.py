"""
AI News REST API Integration Tool
---------------------------------

This script connects to the NewsAPI.org REST API and fetches
recent news articles related to Artificial Intelligence (AI),
then formats them into a clean, readable "Daily AI News Briefing."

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

API_KEY = "YOUR_NEWSAPI_KEY"  # Replace with your real API key
API_URL = "https://newsapi.org/v2/everything"

# Search query for AI-related news
QUERY = "artificial intelligence OR AI OR machine learning"

# ------------------------------------------------------------
# 2. FUNCTION: FETCH AI NEWS
# ------------------------------------------------------------

def fetch_ai_news():
    """
    Sends a GET request to the NewsAPI and returns the JSON response.

    Steps:
    - Build the query parameters
    - Send the request using requests.get()
    - Convert the response to JSON
    - Handle errors gracefully
    """

    params = {
        "q": QUERY,
        "apiKey": API_KEY,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": 5  # Keep it small for readability
    }

    try:
        response = requests.get(API_URL, params=params)
        response.raise_for_status()  # Raises an error for 4xx/5xx responses
        return response.json()

    except requests.exceptions.RequestException as e:
        print("ERROR: Could not fetch AI news.")
        print("Reason:", e)
        return None


# ------------------------------------------------------------
# 3. FUNCTION: FORMAT THE DAILY AI NEWS BRIEFING
# ------------------------------------------------------------

def format_briefing(data):
    """
    Takes the JSON data from the API and formats it into a readable report.

    Steps:
    - Extract article titles, descriptions, URLs
    - Build a friendly text report
    """

    articles = data.get("articles", [])

    if not articles:
        return "No AI news found today."

    report_lines = []
    report_lines.append("🤖 DAILY AI NEWS BRIEFING")
    report_lines.append("---------------------------------------")
    report_lines.append(f"Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    for article in articles:
        title = article.get("title", "No title available")
        desc = article.get("description", "No description available")
        url = article.get("url", "")

        report_lines.append(f"📰 {title}")
        report_lines.append(f"💬 {desc}")
        report_lines.append(f"🔗 {url}\n")

    return "\n".join(report_lines)


# ------------------------------------------------------------
# 4. MAIN FUNCTION: RUN THE WHOLE PROCESS
# ------------------------------------------------------------

def generate_daily_briefing():
    """
    Orchestrates the entire workflow:
    - Fetch AI news
    - Format the report
    - Print it (or email it later)
    """

    data = fetch_ai_news()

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