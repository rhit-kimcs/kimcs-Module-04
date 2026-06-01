"""
Exercise: Auth Pattern Recognition (Python portion)
Module 4 — REST API Fundamentals
Lesson 7 — Practice Exercise
Estimated time: 20 minutes for this script

Complete starter.md first, then implement this script.
"""

import requests

# ============================================================
# EXPERIMENT 1: Unauthenticated request to a PROTECTED endpoint
# GET /user shows your own profile — requires a token.
# ============================================================
print("1. GET /user (protected — requires auth)")
# TODO: GET https://api.github.com/user WITHOUT any auth headers
response = requests.get("https://api.github.com/user", timeout=10)
# TODO: Print the status code (should be 401)
print(f"Status code: {response.status_code}")
# TODO: Print the error message from the JSON response
print(f"Error message: {response.json()['message']}")

# ============================================================
# EXPERIMENT 2: Unauthenticated request to a PUBLIC endpoint
# GET /users/octocat is public — works without auth
# ============================================================
print("\n2. GET /users/octocat (public — no auth needed)")
# TODO: GET https://api.github.com/users/octocat
response = requests.get("https://api.github.com/users/octocat", timeout=10)
# TODO: Print the status code (should be 200)
print(f"Status code: {response.status_code}")
# TODO: Print login, name, public_repos
print(f"Login: {response.json()['login']}")
print(f"Name: {response.json()['name']}")
print(f"Public repos: {response.json()['public_repos']}")
# TODO: Print the X-RateLimit-Limit and X-RateLimit-Remaining headers
print(f"X-RateLimit-Limit: {response.headers.get('X-RateLimit-Limit', 'Not specified')}")
print(f"X-RateLimit-Remaining: {response.headers.get('X-RateLimit-Remaining', 'Not specified')}")

# ============================================================
# AUTH HEADER FACTORY
# ============================================================
def create_auth_headers(api_key: str, auth_type: str) -> dict:
    """
    Return the correct auth headers for a given auth type.

    Args:
        api_key: The token or key value
        auth_type: "bearer" → Authorization: Bearer <key>
                   "api-key" → X-API-Key: <key>

    Returns: headers dict ready for requests
    Raises: ValueError for unknown auth_type
    """
    # TODO: implement
    return {"Authorization": f"Bearer {api_key}"} if auth_type == "bearer" else {"X-API-Key": api_key}

# Test your factory:
print("\n3. Auth header factory demo")
# TODO: call create_auth_headers with "bearer" type and print the result
print(create_auth_headers("bearer", "bearer"))
# TODO: call with "api-key" type and print
print(create_auth_headers("api-key", "api-key"))
# TODO: call with an invalid type and show the ValueError is raised
try:
    create_auth_headers("invalid", "invalid")
except ValueError as e:
    print(e)
