import requests

# Step 1: Send a GET request to a public API
# This URL fetches a list of "to-do" items
response = requests.get("https://jsonplaceholder.typicode.com/todos/1")

# Step 2: Check if it worked and print the data
if response.status_code == 200:
    data = response.json()
    print("Success!")
    print(data)
else:
    print(f"Error: {response.status_code}")