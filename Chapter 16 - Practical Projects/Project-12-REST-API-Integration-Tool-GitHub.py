"""
GitHub REST API Integration Tool
--------------------------------

This script connects to the GitHub REST API to fetch trending repositories
(or recent activity) and formats the results into a clean, readable
"Daily GitHub Briefing" report.

Why this project matters:
- Shows you can authenticate with an API (GitHub token optional)
- Demonstrates JSON parsing and data extraction
- Uses the requests library to interact with REST endpoints
- Produces a formatted report (could be emailed or saved)

ADHD-friendly notes:
- Code is chunked into small labeled sections
- Predictable flow: fetch → parse → format → print
- Lots of comments explaining each step
"""

import requests
from datetime import datetime, timedelta

# ------------------------------------------------------------
# 1. USER SETTINGS — CHANGE THESE TO MATCH YOUR SYSTEM
# ------------------------------------------------------------

# OPTIONAL: GitHub API token (higher rate limits)
GITHUB_TOKEN = None  # Replace with your token or leave as None

# Search for repos updated in the last 24 hours
DAYS_BACK = 1

# GitHub Search API endpoint
API_URL = "https://api.github.com/search/repositories"

# ------------------------------------------------------------
# 2. FUNCTION: FETCH GITHUB TRENDING REPOS
# ------------------------------------------------------------

def fetch_github_news():
    """
    Sends a GET request to the GitHub Search API to find repositories
    updated recently (like a "trending" feed).

    Steps:
    - Build the query parameters
    - Add optional authentication header
    - Send the request using requests.get()
    - Convert the response to JSON
    - Handle errors gracefully
    """

    # Calculate date range for "recent" updates
    since_date = (datetime.utcnow() - timedelta(days=DAYS_BACK)).strftime("%Y-%m-%d")

    params = {
        "q": f"pushed:>{since_date}",
        "sort": "stars",
        "order": "desc",
        "per_page": 5  # Keep it small for readability
    }

    headers = {}
    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"

    try:
        response = requests.get(API_URL, params=params, headers=headers)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        print("ERROR: Could not fetch GitHub data.")
        print("Reason:", e)
        return None


# ------------------------------------------------------------
# 3. FUNCTION: FORMAT THE DAILY GITHUB BRIEFING
# ------------------------------------------------------------

def format_briefing(data):
    """
    Takes the JSON data from the API and formats it into a readable report.

    Steps:
    - Extract repo name, stars, description, URL
    - Build a friendly text report
    """

    items = data.get("items", [])

    if not items:
        return "No recent GitHub activity found."

    report_lines = []
    report_lines.append("🐙 DAILY GITHUB BRIEFING")
    report_lines.append("---------------------------------------")
    report_lines.append(f"Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    for repo in items:
        name = repo.get("full_name", "Unknown Repo")
        stars = repo.get("stargazers_count", 0)
        desc = repo.get("description", "No description provided.")
        url = repo.get("html_url", "")

        report_lines.append(f"📌 {name}")
        report_lines.append(f"⭐ Stars: {stars}")
        report_lines.append(f"📝 {desc}")
        report_lines.append(f"🔗 {url}\n")

    return "\n".join(report_lines)


# ------------------------------------------------------------
# 4. MAIN FUNCTION: RUN THE WHOLE PROCESS
# ------------------------------------------------------------

def generate_daily_briefing():
    """
    Orchestrates the entire workflow:
    - Fetch GitHub data
    - Format the report
    - Print it (or email it later)
    """

    data = fetch_github_news()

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