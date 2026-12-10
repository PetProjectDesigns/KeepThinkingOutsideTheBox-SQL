"""
SYSTEM HEALTH CHECK EMAILER
---------------------------

This script checks:
- Disk usage
- CPU usage
- Website status (optional)

If something is wrong, it sends an email alert.

Why this is great:
- Teaches conditional alerting (only notify when needed)
- Uses psutil for system stats
- Uses smtplib for sending emails
- Helps ADHD brains by automating "check-in" tasks

Before running:
pip install psutil requests
"""

import psutil
import smtplib
import requests
from email.mime.text import MIMEText

# ------------------------------------------------------------
# 1. USER SETTINGS (EDIT THESE)
# ------------------------------------------------------------

# Email settings
EMAIL_SENDER = "your_email@example.com"
EMAIL_PASSWORD = "your_app_password"  # Use an app password, not your real one
EMAIL_RECEIVER = "your_email@example.com"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# Thresholds
DISK_THRESHOLD = 90   # percent full
CPU_THRESHOLD = 85    # percent usage

# Optional: URL to monitor
URL_TO_CHECK = "https://www.google.com"


# ------------------------------------------------------------
# 2. EMAIL SENDING FUNCTION
# ------------------------------------------------------------

def send_alert(subject, message):
    """
    Sends an email alert using SMTP.
    This function is reusable for ANY alert condition.
    """

    # Create the email object
    msg = MIMEText(message)
    msg["Subject"] = subject
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER

    # Connect to the email server
    server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
    server.starttls()  # Secure the connection
    server.login(EMAIL_SENDER, EMAIL_PASSWORD)

    # Send the email
    server.send_message(msg)
    server.quit()

    print("📧 Alert email sent!")


# ------------------------------------------------------------
# 3. DISK USAGE CHECK
# ------------------------------------------------------------

def check_disk_usage():
    """
    Checks how full the main disk is.
    If it's above the threshold, send an alert.
    """

    disk = psutil.disk_usage("/")
    percent_used = disk.percent

    print(f"💾 Disk usage: {percent_used}%")

    if percent_used > DISK_THRESHOLD:
        send_alert(
            subject="⚠️ Disk Space Alert!",
            message=f"Your disk is {percent_used}% full. Time to clean up!"
        )


# ------------------------------------------------------------
# 4. CPU USAGE CHECK
# ------------------------------------------------------------

def check_cpu_usage():
    """
    Checks CPU usage over a short interval.
    If it's above the threshold, send an alert.
    """

    cpu = psutil.cpu_percent(interval=2)

    print(f"🧠 CPU usage: {cpu}%")

    if cpu > CPU_THRESHOLD:
        send_alert(
            subject="⚠️ High CPU Usage!",
            message=f"Your CPU is running at {cpu}%. Something might be wrong."
        )


# ------------------------------------------------------------
# 5. WEBSITE STATUS CHECK
# ------------------------------------------------------------

def check_website_status(url):
    """
    Checks if a website is reachable.
    If it's down, send an alert.
    """

    try:
        response = requests.get(url, timeout=5)

        # Status codes 200–399 = good
        if response.status_code >= 400:
            send_alert(
                subject="⚠️ Website Down!",
                message=f"The website {url} returned status {response.status_code}."
            )
        else:
            print(f"🌐 Website OK: {url}")

    except requests.exceptions.RequestException:
        send_alert(
            subject="⚠️ Website Down!",
            message=f"The website {url} is unreachable."
        )


# ------------------------------------------------------------
# 6. MAIN HEALTH CHECK FUNCTION
# ------------------------------------------------------------

def run_health_check():
    """
    Runs all health checks in order.
    This is the "master switch" for the script.
    """

    print("🔍 Running system health check...\n")

    check_disk_usage()
    check_cpu_usage()

    if URL_TO_CHECK:
        check_website_status(URL_TO_CHECK)

    print("\n✨ Health check complete!")


# ------------------------------------------------------------
# 7. RUN SCRIPT
# ------------------------------------------------------------

run_health_check()