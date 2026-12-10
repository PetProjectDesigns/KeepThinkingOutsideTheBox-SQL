# custom-module-main.py

import requests
import mymodule

response = requests.get("https://jsonplaceholder.typicode.com/users")
if response.status_code == 200:
    data = response.json()
    processed_data = mymodule.process_data(data)
    print(processed_data)
else:
    print("Failed to fetch data")
