"""
Module 4 Project — Part 1: API Exploration
Explore 3 public APIs and document what you find.

Instructions:
- Fill in each TODO section
- Run the script to verify your code works
- Document your findings in comments and print statements
"""

import requests

BASE_URLS = {
    "jsonplaceholder": "https://jsonplaceholder.typicode.com",
    "pokeapi": "https://pokeapi.co/api/v2",
    "restcountries": "https://restcountries.com/v3.1",
}

# ============================================================
# API 1: JSONPlaceholder
# Documentation: https://jsonplaceholder.typicode.com/guide/
# ============================================================

def explore_jsonplaceholder():
    print("\n=== API 1: JSONPlaceholder ===")

    # TODO 1: GET all users
    # Endpoint: GET /users
    # Print each user's name and email
    # Expected: 200 OK, list of 10 users
    response = requests.get(f"{BASE_URLS['jsonplaceholder']}/users")
    users = response.json()
    for user in users:
        print(f"Name: {user['name']}, Email: {user['email']}")

    # TODO 2: GET posts by a specific user
    # Endpoint: GET /posts?userId=<number>
    # Print the count and first post title
    response = requests.get(f"{BASE_URLS['jsonplaceholder']}/posts?userId=1")
    posts = response.json()
    print(f"Count: {len(posts)}, First Post Title: {posts[0]['title']}")

    # TODO 3: POST a new post
    # Endpoint: POST /posts
    # Body: {"title": "...", "body": "...", "userId": 1}
    # Print the status code and returned id
    response = requests.post(f"{BASE_URLS['jsonplaceholder']}/posts", json={"title": "Test Post", "body": "This is a test post", "userId": 1})
    print(f"Status Code: {response.status_code}, Returned ID: {response.json()['id']}")


# ============================================================
# API 2: PokeAPI
# Documentation: https://pokeapi.co/docs/v2
# ============================================================

def explore_pokeapi():
    print("\n=== API 2: PokeAPI ===")

    # TODO 4: GET a specific Pokémon (try ID 1 = Bulbasaur, or 25 = Pikachu)
    # Endpoint: GET /pokemon/<id>
    # Print: name, height, weight, list of abilities
    response = requests.get(f"{BASE_URLS['pokeapi']}/pokemon/1")
    pokemon = response.json()
    print(f"Name: {pokemon['name']}, Height: {pokemon['height']}, Weight: {pokemon['weight']}, Abilities: {pokemon['abilities']}")

    # TODO 5: Follow the first type URL from the Pokémon response
    # The URL is at pokemon["types"][0]["type"]["url"]
    # Print: type name, first 5 Pokémon of that type
    type_url = pokemon["types"][0]["type"]["url"]
    response = requests.get(type_url)
    type_data = response.json()
    print(f"Type: {type_data['name']}, First 5 Pokémon: {type_data['pokemon'][:5]}")

    # TODO 6: Document the response structure in a comment below:
    # Top-level keys in the /pokemon response:
    # ...


# ============================================================
# API 3: REST Countries
# Documentation: https://restcountries.com/#endpoints
# ============================================================

def explore_restcountries():
    print("\n=== API 3: REST Countries ===")

    # TODO 7: GET a country by name (try "Japan" or any country you like)
    # Endpoint: GET /name/<country_name>
    # Print: official name, capital, population, region
    response = requests.get(f"{BASE_URLS['restcountries']}/name/Japan")
    country = response.json()[0]
    print(f"Official Name: {country['name']['official']}, Capital: {country['capital']}, Population: {country['population']}, Region: {country['region']}")

    # TODO 8: GET all countries in a region (try "Europe" or "Asia")
    # Endpoint: GET /region/<region_name>
    # Print: count, first 10 country names alphabetically
    response = requests.get(f"{BASE_URLS['restcountries']}/region/Europe")
    countries = response.json()
    names = sorted(c["name"]["common"] for c in countries)
    print(f"Count: {len(countries)}, First 10 Country Names: {names[:10]}")

    # TODO 9: Handle an error
    # Try a country name that doesn't exist
    # Handle the response gracefully (don't crash)
    response = requests.get(f"{BASE_URLS['restcountries']}/name/DoesNotExist")
    if response.status_code == 404:
        print("Country not found")
    else:
        print(f"Status Code: {response.status_code}, Response: {response.json()}")


# ============================================================
# Run all explorations
# ============================================================

if __name__ == "__main__":
    explore_jsonplaceholder()
    explore_pokeapi()
    explore_restcountries()
    print("\n=== Exploration complete! ===")
