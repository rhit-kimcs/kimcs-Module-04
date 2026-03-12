"""
Exercise: Multi-API Dashboard
Module 4 — REST API Fundamentals
Lesson 10 — Stretch Challenge
Estimated time: 45 minutes

Objective: Combine data from two different APIs into one display.
Handle errors independently — one API being down shouldn't crash everything.
"""

import requests

# ============================================================
# TODO: Implement fetch_user(user_id)
# Fetch a user from JSONPlaceholder.
# Returns: dict with user data, or None if the request fails.
# Use try/except + timeout=10
# ============================================================
def fetch_user(user_id: int = 1):
    """Fetch a user. Returns dict or None on failure."""
    # TODO: implement
    pass

# ============================================================
# TODO: Implement fetch_pokemon(pokemon_id)
# Fetch a Pokémon from PokeAPI.
# Returns: simplified dict with name, types, abilities, hp, speed — or None on failure.
# Use try/except + timeout=10
# ============================================================
def fetch_pokemon(pokemon_id: int = 25):
    """Fetch a Pokémon. Returns dict or None on failure."""
    # TODO: implement
    pass

# ============================================================
# TODO: Implement display_dashboard(user, pokemon)
# Print a combined profile display.
# Handle None values gracefully — show a fallback message if either API failed.
# ============================================================
def display_dashboard(user, pokemon):
    """Print the combined profile dashboard."""
    print("\n" + "=" * 55)
    print("         USER PROFILE + POKÉMON PARTNER")
    print("=" * 55)

    # TODO: Print user section (handle user=None)

    # TODO: Print Pokémon section (handle pokemon=None)

    # TODO: If both are available, print a fun combo stat

if __name__ == "__main__":
    print("Fetching data from 2 APIs...")

    # TODO: Call fetch_user(1) and fetch_pokemon(25)
    # TODO: Call display_dashboard() with the results
    # TODO: Demonstrate resilience by calling display_dashboard(user, None)
    #       to show what happens when one API is down
