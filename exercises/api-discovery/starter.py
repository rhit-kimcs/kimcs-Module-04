"""
Exercise: API Discovery
Module 4 — REST API Fundamentals
Lesson 1 — Stretch Challenge
Estimated time: 30 minutes

Objective: Explore an unfamiliar API by reading responses hands-on.
This skill — figuring out how an API works by using it — is something you'll
do constantly as an AI engineer.

API: PokeAPI — https://pokeapi.co/api/v2/
No authentication required. Free and public.
"""

import requests

BASE_URL = "https://pokeapi.co/api/v2"

# ============================================================
# STEP 1: Discover available resources
# The root endpoint lists what resources the API has.
# ============================================================
# TODO: GET the base URL (BASE_URL + "/")
# TODO: Print the status code
# TODO: Print how many resource types are available (len of response.json())
# TODO: Print a sample of the resource names (first 5 keys)

print("STEP 1: Root endpoint — what resources are available?")
print("-" * 50)
# Your code here

# ============================================================
# STEP 2: Get a specific Pokémon by ID
# ============================================================
# TODO: GET /pokemon/25  (25 = Pikachu)
# TODO: Print: name, height (in metres = height/10), weight (in kg = weight/10)
# TODO: Print all abilities (loop through pokemon["abilities"])
# TODO: Print base stats (loop through pokemon["stats"])

print("\nSTEP 2: Get Pokémon #25")
print("-" * 50)
# Your code here

# ============================================================
# STEP 3: Follow a nested URL from the response
# The Pokémon response contains URLs to related resources.
# ============================================================
# TODO: Get the first type URL from pokemon["types"][0]["type"]["url"]
# TODO: Make a GET request to that URL
# TODO: Print the type name and first 5 Pokémon of that type

print("\nSTEP 3: Follow the first type URL")
print("-" * 50)
# Your code here

# ============================================================
# STEP 4: Document what you found
# ============================================================
# TODO: Add a comment block below describing the /pokemon response structure:
# What are the top-level keys?
# What nested objects did you find?
# What URLs did it contain that you could follow?

# Response structure notes:
# ...
