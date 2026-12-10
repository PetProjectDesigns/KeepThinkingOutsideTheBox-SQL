import requests
from bs4 import BeautifulSoup
import datetime

# -----------------------------------------------------------
# PRICE TRACKER — ADHD-FRIENDLY VERSION
# -----------------------------------------------------------
# This script:
# 1. Downloads a product page (HTML)
# 2. Extracts the product price
# 3. Saves the price to a text file with a timestamp
# 4. Alerts you if the price drops below your chosen threshold
#
# NOTE: This is for educational use only.
#       Always check a website's robots.txt and terms of service.
# -----------------------------------------------------------


# -----------------------------------------------------------
# STEP 1 — Ask the user for the product page URL
# -----------------------------------------------------------
# Pick a simple product page from a retailer that doesn't rely
# heavily on JavaScript. Static HTML = easier scraping.
# -----------------------------------------------------------

url = input("Paste the product URL you want to track: ").strip()


# -----------------------------------------------------------
# STEP 2 — Ask for your target price
# -----------------------------------------------------------
# If the price drops below this number, we notify you.
# -----------------------------------------------------------

target_price = float(input("Enter your target price (e.g., 49.99): "))


# -----------------------------------------------------------
# STEP 3 — Download the webpage
# -----------------------------------------------------------
# 'requests.get()' fetches the raw HTML from the URL.
# We also set a 'User-Agent' header so the site knows
# we're a normal browser and not a bot.
# -----------------------------------------------------------

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

response = requests.get(url, headers=headers)

# If the request fails, stop the script.
if response.status_code != 200:
    print("Error: Could not retrieve the webpage.")
    print("Status code:", response.status_code)
    exit()


# -----------------------------------------------------------
# STEP 4 — Parse the HTML with BeautifulSoup
# -----------------------------------------------------------
# BeautifulSoup turns the messy HTML into a structured object
# we can search through.
# -----------------------------------------------------------

soup = BeautifulSoup(response.text, "html.parser")


# -----------------------------------------------------------
# STEP 5 — Find the price on the page
# -----------------------------------------------------------
# Every website uses different HTML for prices.
# For this example, we try a few common patterns.
#
# You may need to inspect the page (Right-click → Inspect)
# and adjust the selectors for your specific site.
# -----------------------------------------------------------

possible_selectors = [
    {"tag": "span", "class": "price"},          # generic
    {"tag": "span", "class": "a-price-whole"},  # Amazon-style
    {"tag": "span", "class": "product-price"},  # common pattern
    {"tag": "div",  "class": "price"},          # generic div
]

price_text = None

for selector in possible_selectors:
    element = soup.find(selector["tag"], class_=selector["class"])
    if element:
        price_text = element.get_text(strip=True)
        break

# If we still didn't find a price, stop here.
if not price_text:
    print("Could not find a price on the page. Try another site.")
    exit()


# -----------------------------------------------------------
# STEP 6 — Clean the price text
# -----------------------------------------------------------
# Prices often include currency symbols or commas.
# We remove anything that's not a number or decimal point.
# -----------------------------------------------------------

cleaned_price = ""

for char in price_text:
    if char.isdigit() or char == ".":
        cleaned_price += char

current_price = float(cleaned_price)


# -----------------------------------------------------------
# STEP 7 — Save the price to a text file
# -----------------------------------------------------------
# We append a new line each time the script runs.
# This creates a simple price history.
# -----------------------------------------------------------

timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

with open("price_history.txt", "a") as file:
    file.write(f"{timestamp} — ${current_price}\n")

print(f"\nCurrent price: ${current_price}")
print("Saved to price_history.txt")


# -----------------------------------------------------------
# STEP 8 — Compare price to your target
# -----------------------------------------------------------
# If the price is low enough, we alert the user.
# -----------------------------------------------------------

if current_price <= target_price:
    print("\n🎉 GOOD NEWS! The price dropped below your target!")
    print("Go check the product page!")
else:
    print("\nNo price drop yet. Keep checking!")