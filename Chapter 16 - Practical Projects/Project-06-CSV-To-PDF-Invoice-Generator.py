import pandas as pd
from fpdf import FPDF
from datetime import datetime

def create_invoice(client_name, hours, rate, project_name):
    # 1. SETUP THE PDF DOCUMENT
    # 'P' = Portrait, 'mm' = Millimeters, 'A4' = Page size
    pdf = FPDF('P', 'mm', 'A4')
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    # 2. ADD A HEADER (Title)
    pdf.set_font("Arial", 'B', 24)
    pdf.cell(200, 20, txt="INVOICE", ln=True, align='C')
    
    # Add some space (Vertical break)
    pdf.ln(10)

    # 3. ADD CLIENT & DATE INFO
    pdf.set_font("Arial", size=12)
    today_date = datetime.now().strftime("%Y-%m-%d")
    pdf.cell(200, 10, txt=f"Date: {today_date}", ln=True)
    pdf.cell(200, 10, txt=f"Client: {client_name}", ln=True)
    pdf.ln(10) # Line break

    # 4. DRAW A TABLE HEADER
    # Colors: R, G, B (This makes a light grey background)
    pdf.set_fill_color(240, 240, 240)
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(80, 10, "Description", 1, 0, 'C', True)
    pdf.cell(30, 10, "Hours", 1, 0, 'C', True)
    pdf.cell(40, 10, "Rate", 1, 0, 'C', True)
    pdf.cell(40, 10, "Total", 1, 1, 'C', True)

    # 5. CALCULATE TOTAL & ADD ROW
    total_price = hours * rate
    pdf.set_font("Arial", size=12)
    pdf.cell(80, 10, project_name, 1)
    pdf.cell(30, 10, str(hours), 1, 0, 'C')
    pdf.cell(40, 10, f"${rate}", 1, 0, 'C')
    pdf.cell(40, 10, f"${total_price}", 1, 1, 'C')

    # 6. SAVE THE PDF
    # We name the file dynamically based on the client name
    filename = f"Invoice_{client_name.replace(' ', '_')}.pdf"
    pdf.output(filename)
    print(f"Successfully created: {filename}")

# --- MAIN EXECUTION BLOCK ---
# This part tells Python to actually start the work

try:
    # Load the CSV file using pandas
    data = pd.read_csv('invoices.csv')

    # Loop through every row in the spreadsheet
    # index = the row number, row = the data in that row
    for index, row in data.iterrows():
        create_invoice(
            client_name=row['Client'],
            hours=row['Hours'],
            rate=row['Rate'],
            project_name=row['Project']
        )
    print("\nAll invoices have been generated!")

except Exception as e:
    print(f"Oops! Something went wrong: {e}")