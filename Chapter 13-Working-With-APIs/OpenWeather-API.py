# Import requests
import requests

# Step 1: Send a GET request to a weather API
response = requests.get("https://api.openweathermap.org/data/2.5/weather", params={"q": "London", "appid": "your_api_key"})
# Note: You need to request a free API Key from https://api.openweathermap.org & replace your_api_key with the key from openweathermap.org.

# Step 2: Check the status code of the response
if response.status_code == 200:
    print("Request was successful")
    data = response.json()
    print(data)
else:
    print("Failed to retrieve data")