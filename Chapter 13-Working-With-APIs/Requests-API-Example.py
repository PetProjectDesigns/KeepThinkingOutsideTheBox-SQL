import requests

# Step 1: Define the URL (we're looking up 'Pikachu')
url = "https://pokeapi.co/api/v2/pokemon/pikachu"

# Step 2: Send the GET request
response = requests.get(url)

# Step 3: Check the response and print specific info
if response.ok:
    data = response.json()
    
    # Let's extract some specific details instead of printing everything
    name = data['name'].capitalize()
    poke_id = data['id']
    weight = data['weight']
    
    print(f"Data found for {name} (ID: {poke_id})")
    print(f"Weight: {weight}")
else:
    print(f"Error: Could not find that Pokémon. Status code: {response.status_code}")