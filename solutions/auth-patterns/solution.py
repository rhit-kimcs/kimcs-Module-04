"""
Exercise: Auth Pattern Recognition
Module 4 — REST API Fundamentals
Lesson 7 — Practice Exercise (Python portion)
Estimated time: 20 minutes for this script

Objective: Observe the difference between authenticated and unauthenticated requests,
and implement a reusable auth header factory function.
"""

import requests

# ============================================================
# EXPERIMENT 1: Unauthenticated request to a PROTECTED endpoint
# GET /user requires authentication — returns the authenticated user's profile.
# Without auth: 401 Unauthorized
# ============================================================
print("=" * 55)
print("1. GET /user — PROTECTED (requires auth)")
print("=" * 55)

response = requests.get("https://api.github.com/user")
print(f"  Status: {response.status_code}  (expected: 401)")
print(f"  Message: {response.json().get('message', response.text[:100])}")
print(f"  This is expected — /user requires an authenticated token.")

# ============================================================
# EXPERIMENT 2: Unauthenticated request to a PUBLIC endpoint
# GET /users/:username is public — returns any user's public profile.
# No auth needed, but you're rate-limited to 60 req/hour without a token.
# ============================================================
print(f"\n{'=' * 55}")
print("2. GET /users/octocat — PUBLIC (no auth needed)")
print("=" * 55)

response = requests.get("https://api.github.com/users/octocat")
print(f"  Status: {response.status_code}  (expected: 200)")
if response.status_code == 200:
    data = response.json()
    print(f"  User: {data['login']}")
    print(f"  Name: {data['name']}")
    print(f"  Public repos: {data['public_repos']}")

# Show the rate limit info from response headers
limit     = response.headers.get("X-RateLimit-Limit", "?")
remaining = response.headers.get("X-RateLimit-Remaining", "?")
print(f"\n  Rate limit headers:")
print(f"  X-RateLimit-Limit:     {limit}   (max requests/hour without auth)")
print(f"  X-RateLimit-Remaining: {remaining} (requests you have left)")

# ============================================================
# AUTH HEADER FACTORY
# In real applications, you build a function (or class) that
# knows how to format auth headers for different APIs.
# This keeps auth logic in one place — easy to update when tokens rotate.
# ============================================================
print(f"\n{'=' * 55}")
print("3. Auth header factory function")
print("=" * 55)

def create_auth_headers(api_key: str, auth_type: str) -> dict:
    """
    Return the correct Authorization headers for a given auth type.

    Args:
        api_key:   The API key or token value.
        auth_type: "bearer" for OAuth/JWT tokens, "api-key" for custom header APIs.

    Returns:
        dict: Headers dict ready to pass to requests.get(..., headers=headers)

    Raises:
        ValueError: If auth_type is not recognized.

    Examples:
        create_auth_headers("sk-abc123", "bearer")
        → {"Authorization": "Bearer sk-abc123"}

        create_auth_headers("mykey123", "api-key")
        → {"X-API-Key": "mykey123"}
    """
    if auth_type == "bearer":
        # Used by: GitHub, OpenAI, most OAuth 2.0 APIs
        return {"Authorization": f"Bearer {api_key}"}
    elif auth_type == "api-key":
        # Used by: some weather APIs, internal services
        return {"X-API-Key": api_key}
    else:
        raise ValueError(f"Unknown auth_type: '{auth_type}'. Expected 'bearer' or 'api-key'.")

# Test the factory with sample values
openai_headers = create_auth_headers("sk-fake-openai-key", "bearer")
print(f"  OpenAI-style headers:  {openai_headers}")

github_headers = create_auth_headers("ghp_fake_github_token", "bearer")
print(f"  GitHub-style headers:  {github_headers}")

service_headers = create_auth_headers("my-internal-api-key", "api-key")
print(f"  Custom API headers:    {service_headers}")

try:
    create_auth_headers("key", "basic")
except ValueError as e:
    print(f"  ValueError raised for unknown type: {e}")

print("\nIn production, never hardcode real API keys.")
print("Use environment variables: import os; key = os.environ['OPENAI_API_KEY']")
