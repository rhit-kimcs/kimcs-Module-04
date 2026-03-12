"""
Exercise: Request Anatomy Lab
Module 4 — REST API Fundamentals
Lesson 5 — Practice Exercise
Estimated time: 35 minutes

Objective: Inspect the full anatomy of HTTP requests and responses.
Understanding request/response structure is essential for debugging API issues.
"""

import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"

def print_separator(title):
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print('=' * 60)

def display_anatomy(response, label):
    """Display the full anatomy of a request/response pair."""
    req = response.request

    print(f"\n--- REQUEST ---")
    print(f"  Method + URL:  {req.method} {req.url}")
    print(f"  Request headers:")
    for key, value in req.headers.items():
        print(f"    {key}: {value}")

    body = req.body
    if body:
        try:
            parsed = json.loads(body)
            print(f"  Request body (JSON):")
            print(f"    {json.dumps(parsed, indent=4)}")
        except Exception:
            print(f"  Request body: {body}")
    else:
        print(f"  Request body: (none)")

    print(f"\n--- RESPONSE ---")
    print(f"  Status:        {response.status_code} {response.reason}")
    print(f"  Elapsed:       {response.elapsed.total_seconds() * 1000:.0f}ms")
    print(f"  Key headers:")
    for key in ["Content-Type", "Content-Length", "X-Powered-By", "Cache-Control", "ETag"]:
        val = response.headers.get(key)
        if val:
            print(f"    {key}: {val}")

    print(f"  Response body:")
    try:
        body_data = response.json()
        # Pretty-print, truncate if very long
        body_str = json.dumps(body_data, indent=4)
        if len(body_str) > 500:
            body_str = body_str[:500] + "\n    ... (truncated)"
        for line in body_str.split('\n'):
            print(f"    {line}")
    except Exception:
        print(f"    {response.text[:300]}")

# ============================================================
# REQUEST 1: GET a specific user
# ============================================================
print_separator("REQUEST 1: GET /users/1")
r = requests.get(f"{BASE_URL}/users/1")
display_anatomy(r, "GET User")

# ============================================================
# REQUEST 2: POST — create a new post
# ============================================================
print_separator("REQUEST 2: POST /posts (create)")
r = requests.post(f"{BASE_URL}/posts", json={
    "title": "My First API Post",
    "body": "This was sent as JSON in the request body.",
    "userId": 1
})
display_anatomy(r, "POST new post")

# ============================================================
# REQUEST 3: PATCH — partial update
# ============================================================
print_separator("REQUEST 3: PATCH /posts/1 (partial update)")
r = requests.patch(f"{BASE_URL}/posts/1", json={
    "title": "Updated Title via PATCH"
})
display_anatomy(r, "PATCH post title")

print(f"\n{'=' * 60}")
print("Key anatomy concepts:")
print("  Content-Type: tells the receiver how to parse the body (application/json)")
print("  Content-Length: how many bytes in the body")
print("  ETag: a hash of the resource, used for caching and conditional updates")
print("  X-Powered-By: reveals the server tech stack (a security concern in prod)")
print("  Elapsed: total round-trip time — useful for performance monitoring")
