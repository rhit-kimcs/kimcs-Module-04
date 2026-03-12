"""
Exercise: API Discovery
Module 4 — REST API Fundamentals
Lesson 1 — Stretch Challenge
Estimated time: 30 minutes

Objective: Explore an unfamiliar API by making real requests and reading the responses.
This is a core skill — most of your job as an AI engineer involves consuming APIs
you didn't build, using documentation (and hands-on exploration) to figure out how they work.

API: PokeAPI — https://pokeapi.co/api/v2/
"""

import requests

BASE_URL = "https://pokeapi.co/api/v2"

# ============================================================
# STEP 1: Discover what resources are available
# The root endpoint of well-designed APIs often lists available resources.
# ============================================================
print("=" * 55)
print("STEP 1: Available resource types at the root endpoint")
print("=" * 55)

response = requests.get(f"{BASE_URL}/")
if response.status_code == 200:
    resources = response.json()
    # Print a sample of available resource names
    sample = list(resources.keys())[:10]
    print(f"Status: {response.status_code}")
    print(f"Total resource types: {len(resources)}")
    print(f"Sample: {sample}")
else:
    print(f"Root endpoint returned {response.status_code} — exploring specific endpoints instead")

# ============================================================
# STEP 2: Get a specific Pokémon by ID
# PokeAPI uses numeric IDs. ID 25 = Pikachu (reliable and well-known for testing).
# ============================================================
print(f"\n{'=' * 55}")
print("STEP 2: Get Pokémon #25 (Pikachu)")
print("=" * 55)

response = requests.get(f"{BASE_URL}/pokemon/25")
poke = response.json()

print(f"Status: {response.status_code}")
print(f"Name:   {poke['name'].title()}")
print(f"ID:     {poke['id']}")
print(f"Height: {poke['height'] / 10}m  Weight: {poke['weight'] / 10}kg")

print("\nAbilities:")
for ability_entry in poke["abilities"]:
    hidden = " (hidden)" if ability_entry["is_hidden"] else ""
    print(f"  - {ability_entry['ability']['name']}{hidden}")

print("\nBase stats:")
for stat in poke["stats"]:
    bar = "█" * (stat["base_stat"] // 10)
    print(f"  {stat['stat']['name']:<20} {stat['base_stat']:>3}  {bar}")

# ============================================================
# STEP 3: Follow a nested resource URL from the response
# APIs often return URLs to related resources — this is called HATEOAS.
# Instead of hardcoding the URL, we follow the URL the API gave us.
# ============================================================
print(f"\n{'=' * 55}")
print("STEP 3: Follow the first type URL from the response")
print("=" * 55)

# The Pokémon response contains URLs to type resources — follow one
first_type_url = poke["types"][0]["type"]["url"]
first_type_name = poke["types"][0]["type"]["name"]
print(f"Following URL for type '{first_type_name}': {first_type_url}")

type_response = requests.get(first_type_url)
type_data = type_response.json()

print(f"\nType name: {type_data['name']}")
print(f"Total Pokémon with this type: {len(type_data['pokemon'])}")
print(f"First 5 Pokémon of type '{first_type_name}':")
for entry in type_data["pokemon"][:5]:
    print(f"  - {entry['pokemon']['name']}")

# ============================================================
# STEP 4: Document the JSON structure
# ============================================================
print(f"\n{'=' * 55}")
print("STEP 4: Response structure documentation")
print("=" * 55)

print("""
PokeAPI /pokemon/{id} response structure:
  id           (int)    — Pokémon's national Pokédex number
  name         (str)    — lowercase name
  height       (int)    — in decimetres (divide by 10 for metres)
  weight       (int)    — in hectograms (divide by 10 for kg)
  base_experience (int) — XP gained when defeating this Pokémon

  abilities    (list)   — each item has:
    ability.name (str)  — ability name
    ability.url  (str)  — URL to full ability details
    is_hidden   (bool)  — hidden abilities are rarer
    slot        (int)   — position (1, 2, or 3)

  types        (list)   — each item has:
    type.name   (str)   — e.g. "electric"
    type.url    (str)   — URL to full type details
    slot        (int)   — primary (1) or secondary (2) type

  stats        (list)   — each item has:
    stat.name   (str)   — e.g. "hp", "attack", "speed"
    base_stat   (int)   — the raw stat value
    effort      (int)   — EV yield

Lesson: Well-documented APIs use consistent patterns.
URLs in responses (HATEOAS) let you navigate without hardcoding paths.
""")
