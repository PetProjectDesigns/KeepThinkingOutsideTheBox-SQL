"""
WEBSITE DISTRACTION BLOCKER
---------------------------

This script edits your computer's HOSTS file to block distracting websites
during your "deep work" hours.

How it works:
- The HOSTS file can override DNS lookups.
- If we redirect a website (like facebook.com) to 127.0.0.1,
  your browser can't reach it.
- During deep work hours, the script adds block entries.
- Outside those hours, it removes them.

Why this helps:
- ADHD brains often open distracting sites impulsively.
- This creates a digital "speed bump" that stops the habit before it starts.

Key Concepts:
- File permissions (HOSTS file requires admin rights)
- datetime objects for time-based logic
"""

import datetime
import time

# ------------------------------------------------------------
# 1. USER SETTINGS
# ------------------------------------------------------------

# Path to the HOSTS file (Windows example)
HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"

# Redirect address (local machine)
REDIRECT_IP = "127.0.0.1"

# Websites to block
WEBSITES = [
    "facebook.com",
    "www.facebook.com",
    "twitter.com",
    "www.twitter.com",
    "instagram.com",
    "www.instagram.com",
    "tiktok.com",
    "www.tiktok.com"
]

# Deep work hours (24-hour format)
START_HOUR = 9   # 9 AM
END_HOUR = 17    # 5 PM

# ------------------------------------------------------------
# 2. MAIN LOOP
# ------------------------------------------------------------

def run_blocker():
    """
    Checks the current time and either:
    - Adds block entries during deep work hours
    - Removes block entries outside those hours
    """

    while True:
        now = datetime.datetime.now()
        current_hour = now.hour

        # Are we inside deep work hours?
        if START_HOUR <= current_hour < END_HOUR:
            print("🔒 Deep work mode ON — blocking distracting websites.")

            with open(HOSTS_PATH, "r+") as file:
                content = file.read()

                # Add block entries if missing
                for site in WEBSITES:
                    entry = f"{REDIRECT_IP} {site}\n"
                    if site not in content:
                        file.write(entry)
                        print(f"Blocked: {site}")

        else:
            print("🔓 Deep work mode OFF — unblocking websites.")

            with open(HOSTS_PATH, "r+") as file:
                content = file.readlines()
                file.seek(0)

                # Rewrite file without blocked entries
                for line in content:
                    if not any(site in line for site in WEBSITES):
                        file.write(line)

                file.truncate()

        # Wait 5 seconds before checking again
        time.sleep(5)

# ------------------------------------------------------------
# 3. RUN THE SCRIPT
# ------------------------------------------------------------

print("✨ Website Distraction Blocker is running...")
print("Press CTRL+C to stop.\n")
run_blocker()