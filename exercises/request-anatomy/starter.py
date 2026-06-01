"""
Exercise: Request Anatomy Lab
Module 4 — REST API Fundamentals
Lesson 5 — Practice Exercise
Estimated time: 35 minutes

Objective: Inspect the full anatomy of HTTP requests and responses.
Understanding this structure is essential for debugging API issues.
"""

import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"

def print_separator(title):
    """Print a section separator."""
    print(f"\n{'=' * 55}")
    print(f"  {title}")
    print('=' * 55)

# ============================================================
# TODO: Implement display_anatomy(response, label)
# It should print:
# --- REQUEST ---
#   Method + URL
#   Request headers (all of them)
#   Request body (if any), pretty-printed as JSON
# --- RESPONSE ---
#   Status code + reason
#   Elapsed time in ms
#   Key headers: Content-Type, Content-Length, ETag, Cache-Control
#   Response body (pretty-printed, truncated if > 500 chars)
# ============================================================
def display_anatomy(response, label):
    """Display the full anatomy of a request/response pair."""
    req = response.request

    print(f"\n--- REQUEST ---")
    # TODO: print method + URL
    print(f"{req.method} {req.url}")
    # TODO: print all request headers
    for header, value in req.headers.items():
        print(f"{header}: {value}")
    # TODO: print request body (if any)
    if req.body:
        try:
            parsed = json.loads(req.body)
            print(json.dumps(parsed, indent=4))
        except (json.JSONDecodeError, TypeError):
            print(req.body)

    print(f"\n--- RESPONSE ---")
    # TODO: print status code + reason
    print(f"{response.status_code} {response.reason}")
    # TODO: print elapsed time in ms
    print(f"{response.elapsed.total_seconds() * 1000:.0f}ms")
    # TODO: print key response headers
    for header in ["Content-Type", "Content-Length", "ETag", "Cache-Control"]:
        value = response.headers.get(header)
        if value:
            print(f"{header}: {value}")
    # TODO: print response body (pretty-printed)
    print(json.dumps(response.json(), indent=4))

# ============================================================
# Make 3 requests and display their anatomy
# ============================================================

print_separator("REQUEST 1: GET /users/1")
response = requests.get(f"{BASE_URL}/users/1")
# TODO: Make the request and call display_anatomy()
display_anatomy(response, "GET User")

print_separator("REQUEST 2: POST /posts")
# TODO: POST with json body {"title": "...", "body": "...", "userId": 1}
response = requests.post(f"{BASE_URL}/posts", json={"title": "...", "body": "...", "userId": 1})
# TODO: call display_anatomy()
display_anatomy(response, "POST new post")

print_separator("REQUEST 3: PATCH /posts/1")
# TODO: PATCH with json body {"title": "Updated Title"}
response = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Updated Title"})
# TODO: call display_anatomy()
display_anatomy(response, "PATCH post title")
