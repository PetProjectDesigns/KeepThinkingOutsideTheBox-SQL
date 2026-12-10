import tkinter as tk
from tkinter import messagebox, ttk
import pandas as pd
import os

# --- DATA LOGIC ---
FILE_NAME = "my_events_gui.csv"

def load_data():
    if os.path.exists(FILE_NAME):
        df = pd.read_csv(FILE_NAME)
        df['Date'] = pd.to_datetime(df['Date']).dt.strftime('%Y-%m-%d')
        return df.sort_values(by="Date")
    return pd.DataFrame(columns=["Date", "Event", "Category"])

def save_data(df):
    df.to_csv(FILE_NAME, index=False)

# --- GUI CLASS ---
class CalendarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ADHD External Brain - Event Manager")
        self.root.geometry("600x500")
        self.df = load_data()

        # 1. INPUT SECTION (The "Thought Capture" Zone)
        frame = tk.Frame(self.root, pady=10)
        frame.pack()

        tk.Label(frame, text="Date (YYYY-MM-DD):").grid(row=0, column=0)
        self.ent_date = tk.Entry(frame)
        self.ent_date.grid(row=0, column=1)

        tk.Label(frame, text="Event:").grid(row=1, column=0)
        self.ent_event = tk.Entry(frame)
        self.ent_event.grid(row=1, column=1)

        tk.Label(frame, text="Category:").grid(row=2, column=0)
        self.ent_cat = tk.Entry(frame)
        self.ent_cat.grid(row=2, column=1)

        # 2. BUTTONS
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Add Event", command=self.add_item, bg="#d4edda").pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Update Selected", command=self.update_item, bg="#fff3cd").pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Delete Selected", command=self.delete_item, bg="#f8d7da").pack(side=tk.LEFT, padx=5)

        # 3. DATA VIEW (The Treeview)
        # This is like a spreadsheet inside your window
        self.tree = ttk.Treeview(self.root, columns=("Date", "Event", "Category"), show='headings')
        self.tree.heading("Date", text="Date")
        self.tree.heading("Event", text="Event")
        self.tree.heading("Category", text="Category")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Bind click event to populate fields for editing
        self.tree.bind("<<TreeviewSelect>>", self.fill_fields)

        self.refresh_table()

    def refresh_table(self):
        # Clear the table and reload from the DataFrame
        for item in self.tree.get_children():
            self.tree.delete(item)
        for _, row in self.df.iterrows():
            self.tree.insert("", tk.END, values=list(row))

    def fill_fields(self, event):
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])['values']
            self.ent_date.delete(0, tk.END); self.ent_date.insert(0, values[0])
            self.ent_event.delete(0, tk.END); self.ent_event.insert(0, values[1])
            self.ent_cat.delete(0, tk.END); self.ent_cat.insert(0, values[2])

    def add_item(self):
        new_row = {"Date": self.ent_date.get(), "Event": self.ent_event.get(), "Category": self.ent_cat.get()}
        self.df = pd.concat([self.df, pd.DataFrame([new_row])], ignore_index=True)
        self.finalize_change()

    def delete_item(self):
        selected = self.tree.selection()
        if not selected: return
        # Get the index of the selected row
        idx = self.tree.index(selected[0])
        self.df = self.df.drop(self.df.index[idx]).reset_index(drop=True)
        self.finalize_change()

    def update_item(self):
        selected = self.tree.selection()
        if not selected: return
        idx = self.tree.index(selected[0])
        self.df.iloc[idx] = [self.ent_date.get(), self.ent_event.get(), self.ent_cat.get()]
        self.finalize_change()

    def finalize_change(self):
        # Sort, save, and refresh UI
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        self.df = self.df.sort_values(by="Date")
        save_data(self.df)
        self.refresh_table()
        # Clear entries
        self.ent_date.delete(0, tk.END); self.ent_event.delete(0, tk.END); self.ent_cat.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = CalendarApp(root)
    root.mainloop()