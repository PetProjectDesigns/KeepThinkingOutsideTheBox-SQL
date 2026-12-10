"""
AUTOMATED BODY DOUBLING TIMER
-----------------------------

This script creates a simple Pomodoro-style timer designed for ADHD brains.
It helps simulate "body doubling" — the feeling of working alongside someone
who keeps you anchored and aware of time passing.

Why this helps:
- ADHD often comes with "time blindness" (time feels invisible or slippery)
- External timers create structure without needing willpower
- Notifications act like a gentle coworker saying "Focus now" or "Break time!"

Key Concepts:
- time.sleep() for countdowns
- loops for repeating cycles
- plyer.notification for desktop pop-ups
"""

import time
from plyer import notification

# ------------------------------------------------------------
# 1. USER SETTINGS (You can change these!)
# ------------------------------------------------------------

# How long to focus (in minutes)
FOCUS_MINUTES = 25

# How long to break (in minutes)
BREAK_MINUTES = 5

# How many cycles to run (1 cycle = focus + break)
CYCLES = 4

# ------------------------------------------------------------
# 2. HELPER FUNCTION: SEND A DESKTOP NOTIFICATION
# ------------------------------------------------------------

def send_notification(title, message):
    """
    Sends a desktop notification using plyer.
    This works on Windows, macOS, and Linux.

    title: The bold text at the top of the notification
    message: The smaller text underneath
    """
    notification.notify(
        title=title,
        message=message,
        timeout=5  # notification stays on screen for 5 seconds
    )

# ------------------------------------------------------------
# 3. COUNTDOWN FUNCTION (BEGINNER-FRIENDLY)
# ------------------------------------------------------------

def countdown(minutes):
    """
    Counts down the given number of minutes.
    Shows the remaining time in the terminal.

    This uses a loop that sleeps for 1 second at a time.
    That makes it easy to understand and modify.
    """
    total_seconds = minutes * 60

    while total_seconds > 0:
        # Convert seconds to MM:SS format
        mins = total_seconds // 60
        secs = total_seconds % 60

        # Print the time left (end="\r" keeps it on one line)
        print(f"Time left: {mins:02d}:{secs:02d}", end="\r")

        time.sleep(1)  # wait 1 second
        total_seconds -= 1

    print()  # move to a new line when countdown ends

# ------------------------------------------------------------
# 4. MAIN LOOP: RUN THE BODY DOUBLING CYCLES
# ------------------------------------------------------------

print("Automated Body Doubling Timer Started!")
print("Press CTRL+C to stop at any time.\n")

for cycle in range(1, CYCLES + 1):

    print(f"--- Cycle {cycle} of {CYCLES} ---")

    # ------------------ FOCUS TIME ------------------
    send_notification(
        title="Focus Time",
        message="Your body double is here. Let's get started!"
    )
    print("Focus time! Stay with it — you've got this.")
    countdown(FOCUS_MINUTES)

    # ------------------ BREAK TIME ------------------
    send_notification(
        title="Break Time",
        message="Nice work! Time to stretch, breathe, or grab water."
    )
    print("Break time! Move around a little.")
    countdown(BREAK_MINUTES)

print("\n All cycles complete! Amazing job showing up for yourself.")
send_notification(
    title="Session Complete",
    message="You finished all your focus cycles. Proud of you!"
)