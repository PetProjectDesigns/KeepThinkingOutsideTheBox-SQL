# Import requests
import requests

# Step 1: Test GET request
response = requests.get("http://127.0.0.1:5000/books")
print(response.json())

# Step 2: Test POST request
new_book = {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald"}
response = requests.post("http://127.0.0.1:5000/books", json=new_book)
print(response.json())