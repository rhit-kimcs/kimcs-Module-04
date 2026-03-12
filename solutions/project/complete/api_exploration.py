"""
Module 4 Project — Part 1 Solution: API Exploration
Complete implementation exploring JSONPlaceholder, PokeAPI, and REST Countries.
"""

import requests

BASE_URLS = {
    "jsonplaceholder": "https://jsonplaceholder.typicode.com",
    "pokeapi": "https://pokeapi.co/api/v2",
    "restcountries": "https://restcountries.com/v3.1",
}

# ============================================================
# API 1: JSONPlaceholder
# A free, fake REST API for testing — no auth required.
# All write operations (POST/PUT/PATCH/DELETE) are simulated;
# the server returns realistic responses but doesn't persist data.
# ============================================================

def explore_jsonplaceholder():
    print("\n=== API 1: JSONPlaceholder ===")
    base = BASE_URLS["jsonplaceholder"]

    # --- Request 1: GET all users ---
    try:
        response = requests.get(f"{base}/users", timeout=10)
        response.raise_for_status()
        users = response.json()
        print(f"\nGET /users — Status: {response.status_code}")
        print(f"Total users: {len(users)}")
        for user in users:
            print(f"  {user['name']:<25} {user['email']}")
    except requests.RequestException as e:
        print(f"  Error fetching users: {e}")

    # --- Request 2: GET posts by user 3 ---
    # Query parameters (?key=value) let the server filter results.
    try:
        response = requests.get(f"{base}/posts", params={"userId": 3}, timeout=10)
        response.raise_for_status()
        posts = response.json()
        print(f"\nGET /posts?userId=3 — Status: {response.status_code}")
        print(f"Posts by user 3: {len(posts)}")
        if posts:
            print(f"First post title: {posts[0]['title']}")
    except requests.RequestException as e:
        print(f"  Error fetching posts: {e}")

    # --- Request 3: POST a new post ---
    # The json= parameter automatically sets Content-Type: application/json.
    try:
        payload = {
            "title": "My API Exploration Post",
            "body": "Exploring JSONPlaceholder as part of Module 4.",
            "userId": 1,
        }
        response = requests.post(f"{base}/posts", json=payload, timeout=10)
        response.raise_for_status()
        created = response.json()
        print(f"\nPOST /posts — Status: {response.status_code}")
        print(f"Created post id: {created['id']}")
        print(f"Title: {created['title']}")
    except requests.RequestException as e:
        print(f"  Error creating post: {e}")


# ============================================================
# API 2: PokeAPI
# A comprehensive, read-only Pokémon database.
# Responses contain many nested objects and embedded URLs to
# related resources — great for practising "follow the URL" patterns.
# ============================================================

def explore_pokeapi():
    print("\n=== API 2: PokeAPI ===")
    base = BASE_URLS["pokeapi"]

    # --- Request 4: GET Pikachu (ID 25) ---
    try:
        response = requests.get(f"{base}/pokemon/25", timeout=10)
        response.raise_for_status()
        pokemon = response.json()
        print(f"\nGET /pokemon/25 — Status: {response.status_code}")
        print(f"Name:   {pokemon['name'].capitalize()}")
        print(f"Height: {pokemon['height'] / 10} m")
        print(f"Weight: {pokemon['weight'] / 10} kg")
        abilities = [a["ability"]["name"] for a in pokemon["abilities"]]
        print(f"Abilities: {', '.join(abilities)}")
        types = [t["type"]["name"] for t in pokemon["types"]]
        print(f"Types: {', '.join(types)}")
    except requests.RequestException as e:
        print(f"  Error fetching Pokémon: {e}")
        return

    # --- Request 5: Follow the first type URL ---
    # The response embeds URLs to related resources.
    # This "hypermedia" pattern (HATEOAS) lets clients navigate the API
    # without hard-coding every endpoint.
    try:
        type_url = pokemon["types"][0]["type"]["url"]
        type_response = requests.get(type_url, timeout=10)
        type_response.raise_for_status()
        type_data = type_response.json()
        type_pokemon = type_data["pokemon"][:5]
        print(f"\nGET {type_url}")
        print(f"Type: {type_data['name']}")
        print("First 5 Pokémon of this type:")
        for entry in type_pokemon:
            print(f"  - {entry['pokemon']['name']}")
    except requests.RequestException as e:
        print(f"  Error fetching type: {e}")

    # --- Request 6 (bonus): GET a named Pokémon ---
    try:
        response = requests.get(f"{base}/pokemon/bulbasaur", timeout=10)
        response.raise_for_status()
        b = response.json()
        print(f"\nGET /pokemon/bulbasaur — Status: {response.status_code}")
        stats = {s["stat"]["name"]: s["base_stat"] for s in b["stats"]}
        print(f"Base stats: HP={stats.get('hp')}  Attack={stats.get('attack')}  Speed={stats.get('speed')}")
    except requests.RequestException as e:
        print(f"  Error fetching Bulbasaur: {e}")

    # Response structure notes for /pokemon:
    # Top-level keys include: abilities, base_experience, forms, game_indices,
    #   height, held_items, id, is_default, location_area_encounters, moves,
    #   name, order, past_types, species, sprites, stats, types, weight
    # Key nested objects:
    #   abilities[].ability.url  — URL to fetch full ability detail
    #   types[].type.url         — URL to fetch full type detail (followed above)
    #   stats[].stat.name + base_stat — base stat values
    #   sprites                  — dict of image URLs (front_default, etc.)


# ============================================================
# API 3: REST Countries
# Returns detailed country data. Responses are lists (even for single
# country lookups by name), so always index with [0] after a name search.
# ============================================================

def explore_restcountries():
    print("\n=== API 3: REST Countries ===")
    base = BASE_URLS["restcountries"]

    # --- Request 7: GET Japan by name ---
    try:
        response = requests.get(f"{base}/name/Japan", timeout=10)
        response.raise_for_status()
        # /name returns a list — take the first result
        countries = response.json()
        country = countries[0]
        print(f"\nGET /name/Japan — Status: {response.status_code}")
        print(f"Official name: {country['name']['official']}")
        print(f"Capital:       {country.get('capital', ['N/A'])[0]}")
        print(f"Population:    {country['population']:,}")
        print(f"Region:        {country['region']}")
        currencies = country.get("currencies", {})
        currency_names = [v["name"] for v in currencies.values()]
        print(f"Currency:      {', '.join(currency_names)}")
    except requests.RequestException as e:
        print(f"  Error fetching Japan: {e}")

    # --- Request 8: GET all countries in Europe ---
    try:
        response = requests.get(f"{base}/region/Europe", timeout=10)
        response.raise_for_status()
        countries = response.json()
        print(f"\nGET /region/Europe — Status: {response.status_code}")
        print(f"Total countries in Europe: {len(countries)}")
        names = sorted([c["name"]["common"] for c in countries])
        print("First 10 alphabetically:")
        for name in names[:10]:
            print(f"  {name}")
    except requests.RequestException as e:
        print(f"  Error fetching Europe region: {e}")

    # --- Request 9: Handle a nonexistent country gracefully ---
    # The API returns 404 with a JSON body when a country isn't found.
    try:
        response = requests.get(f"{base}/name/Neverland", timeout=10)
        if response.status_code == 404:
            error = response.json()
            print(f"\nGET /name/Neverland — Status: {response.status_code}")
            print(f"Error message: {error.get('message', 'Not found')}")
        else:
            response.raise_for_status()
    except requests.RequestException as e:
        print(f"  Network error: {e}")


# ============================================================
# Run all explorations
# ============================================================

if __name__ == "__main__":
    try:
        explore_jsonplaceholder()
    except Exception as e:
        print(f"JSONPlaceholder exploration failed: {e}")

    try:
        explore_pokeapi()
    except Exception as e:
        print(f"PokeAPI exploration failed: {e}")

    try:
        explore_restcountries()
    except Exception as e:
        print(f"REST Countries exploration failed: {e}")

    print("\n=== Exploration complete! ===")
