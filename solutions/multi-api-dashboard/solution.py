"""
Exercise: Multi-API Dashboard
Module 4 — REST API Fundamentals
Lesson 10 — Stretch Challenge
Estimated time: 45 minutes

Objective: Consume two different APIs in one script and combine their data
into a single output. Handle the case where one API is unavailable.

Multi-API pattern:
- Make each API call independently (don't chain them — one failure shouldn't kill all)
- Use try/except around each external call
- Combine results at the end, gracefully handling any None values
"""

import requests
import random

# ============================================================
# API CALL FUNCTIONS
# Each is isolated — an exception in one doesn't crash the other.
# ============================================================

def fetch_user(user_id: int = 1) -> dict | None:
    """Fetch a user from JSONPlaceholder. Returns dict or None on failure."""
    try:
        response = requests.get(
            f"https://jsonplaceholder.typicode.com/users/{user_id}",
            timeout=10
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"  [Warning] JSONPlaceholder unavailable: {e}")
        return None

def fetch_pokemon(pokemon_id: int = 25) -> dict | None:
    """Fetch a Pokémon from PokeAPI. Returns simplified dict or None on failure."""
    try:
        response = requests.get(
            f"https://pokeapi.co/api/v2/pokemon/{pokemon_id}",
            timeout=10
        )
        response.raise_for_status()
        data = response.json()
        # Extract just what we need — the full response is very large
        return {
            "name": data["name"].title(),
            "id": data["id"],
            "height_m": data["height"] / 10,
            "weight_kg": data["weight"] / 10,
            "types": [t["type"]["name"] for t in data["types"]],
            "hp": next(s["base_stat"] for s in data["stats"] if s["stat"]["name"] == "hp"),
            "speed": next(s["base_stat"] for s in data["stats"] if s["stat"]["name"] == "speed"),
            "abilities": [a["ability"]["name"] for a in data["abilities"] if not a["is_hidden"]],
        }
    except requests.RequestException as e:
        print(f"  [Warning] PokeAPI unavailable: {e}")
        return None
    except (KeyError, StopIteration) as e:
        print(f"  [Warning] Unexpected PokeAPI response format: {e}")
        return None

# ============================================================
# DASHBOARD DISPLAY
# ============================================================

def display_dashboard(user: dict | None, pokemon: dict | None):
    """Print the combined user + Pokémon profile."""
    print("\n" + "═" * 55)
    print("         ✨  YOUR PROFILE + POKÉMON PARTNER  ✨")
    print("═" * 55)

    # User section
    print("\n👤  USER PROFILE")
    print("─" * 40)
    if user:
        print(f"  Name:     {user['name']}")
        print(f"  Email:    {user['email']}")
        print(f"  City:     {user['address']['city']}")
        print(f"  Company:  {user['company']['name']}")
        catch_phrase = user['company'].get('catchPhrase', '')
        if catch_phrase:
            print(f"  Motto:    \"{catch_phrase}\"")
    else:
        print("  [User data unavailable — JSONPlaceholder may be down]")

    # Pokémon partner section
    print("\n🎮  POKÉMON PARTNER")
    print("─" * 40)
    if pokemon:
        types_str = " / ".join(t.title() for t in pokemon["types"])
        abilities_str = ", ".join(pokemon["abilities"])
        print(f"  Name:      #{pokemon['id']} {pokemon['name']}")
        print(f"  Type:      {types_str}")
        print(f"  Height:    {pokemon['height_m']}m")
        print(f"  Weight:    {pokemon['weight_kg']}kg")
        print(f"  HP:        {pokemon['hp']}")
        print(f"  Speed:     {pokemon['speed']}")
        print(f"  Abilities: {abilities_str}")
    else:
        print("  [Pokémon data unavailable — PokeAPI may be down]")

    # Combined fun section (only if both APIs worked)
    if user and pokemon:
        print("\n⚡  FUN COMBO STATS")
        print("─" * 40)
        # Use the user's name length to pick a stat comparison
        name_length = len(user["name"])
        print(f"  {user['name'].split()[0]}'s name has {name_length} letters.")
        if name_length > pokemon["speed"]:
            print(f"  Impressive! That's longer than {pokemon['name']}'s speed stat ({pokemon['speed']}).")
        else:
            print(f"  {pokemon['name']}'s speed ({pokemon['speed']}) outpaces your name length!")
        print(f"  Combined HP: {pokemon['hp']} (that's how many emails {user['name'].split()[0]} probably")
        print(f"  sends before lunch, judging by their motto.)")

    print("\n" + "═" * 55)

# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":
    print("Fetching data from 2 APIs...\n")

    # Use fixed IDs for determinism — makes testing and demos reliable
    # In a real app, you might use a random ID or user input
    user = fetch_user(user_id=1)
    pokemon = fetch_pokemon(pokemon_id=25)  # 25 = Pikachu

    display_dashboard(user, pokemon)

    # Show the resilience: what happens if one API is down?
    print("\n[Resilience demo: simulating PokeAPI failure]")
    display_dashboard(user, None)
