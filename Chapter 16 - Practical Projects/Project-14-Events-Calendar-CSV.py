import pandas as pd
import os
from datetime import datetime

# --- CONFIGURATION ---
FILE_NAME = "my_events.csv"

def load_calendar():
    """Loads the CSV file or creates a new one if it doesn't exist."""
    if os.path.exists(FILE_NAME):
        # Load the existing calendar
        return pd.read_csv(FILE_NAME)
    else:
        # Create a blank slate with the right headers
        return pd.DataFrame(columns=["Date", "Event", "Category"])

def save_calendar(df):
    """Saves the current data back to the CSV file."""
    # We sort by date before saving so the file stays organized!
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values(by="Date")
    df.to_csv(FILE_NAME, index=False)
    print(f"\n✅ Calendar saved to {FILE_NAME}")

def add_event(df):
    """Prompts the user for details and adds a new row."""
    print("\n--- ➕ Add New Event ---")
    date_input = input("Enter date (YYYY-MM-DD): ")
    event_name = input("What is the event?: ").strip().title()
    category = input("Category (Work, Personal, Hobby): ").strip().title()

    # Create a new mini-dataframe for this one row
    new_row = pd.DataFrame([{
        "Date": date_input, 
        "Event": event_name, 
        "Category": category
    }])

    # Combine it with the main calendar
    updated_df = pd.concat([df, new_row], ignore_index=True)
    return updated_df

def view_calendar(df):
    """Displays the events in a clean format."""
    print("\n--- 📅 Your Upcoming Events ---")
    if df.empty:
        print("Your calendar is currently empty. Go do something fun!")
    else:
        # Sort temporarily for viewing
        df['Date'] = pd.to_datetime(df['Date'])
        sorted_df = df.sort_values(by="Date")
        # Format the date for the screen so it's easy to read
        print(sorted_df.to_string(index=False))

# --- THE MAIN LOOP ---
def main():
    my_cal = load_calendar()
    
    while True:
        print("\n1. View Calendar")
        print("2. Add Event")
        print("3. Save & Exit")
        
        choice = input("\nWhat would you like to do? (1-3): ")
        
        if choice == '1':
            view_calendar(my_cal)
        elif choice == '2':
            my_cal = add_event(my_cal)
        elif choice == '3':
            save_calendar(my_cal)
            print("Goodbye! Don't forget your appointments!")
            break
        else:
            print("❌ Invalid choice. Please pick 1, 2, or 3.")

if __name__ == "__main__":
    main()