"""
Exercise: Status Code Detective
Module 4 — REST API Fundamentals
Lesson 4 — Practice Exercise
Estimated time: 25 minutes

Objective: Observe real HTTP status codes by making requests that trigger each
code family. Build a reusable report function you'll use in future exercises.

Status code families:
  1xx — Informational (rare in practice)
  2xx — Success: 200 OK, 201 Created, 204 No Content
  3xx — Redirection: 301 Moved, 302 Found
  4xx — Client error: 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found
  5xx — Server error: 500 Internal Server Error, 503 Service Unavailable
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# ============================================================
# REUSABLE REPORT FUNCTION
# This pattern — a function that wraps a raw API call and returns
# structured output — is the foundation of an API client class.
# ============================================================
def report(method, url, **kwargs):
    """Make a request and return a formatted report dict."""
    response = requests.request(method, url, **kwargs)
    status = response.status_code

    # Classify by status code family
    if 200 <= status < 300:
        category = "✅ Success"
    elif 300 <= status < 400:
        category = "↩️  Redirect"
    elif 400 <= status < 500:
        category = "⚠️  Client Error"
    else:
        category = "🔥 Server Error"

    # Map common codes to human descriptions
    descriptions = {
        200: "OK — request succeeded, resource returned",
        201: "Created — new resource created successfully",
        204: "No Content — success but no body returned",
        400: "Bad Request — the request data is malformed",
        401: "Unauthorized — authentication required",
        403: "Forbidden — authenticated but not permitted",
        404: "Not Found — resource doesn't exist at this URL",
        405: "Method Not Allowed — this method isn't supported here",
        422: "Unprocessable Entity — request understood but semantically invalid",
        500: "Internal Server Error — the server crashed or errored",
    }
    description = descriptions.get(status, "Unknown status code")

    return {
        "method": method,
        "url": url,
        "status": status,
        "category": category,
        "description": description,
    }

def print_report(r):
    print(f"  {r['method']:<7} {r['url']:<45}")
    print(f"          {r['status']}  {r['category']}")
    print(f"          {r['description']}\n")

# ============================================================
# 6 REQUESTS
# ============================================================

print("Status Code Detective\n")

# 1. Successful GET — resource exists
r = report("GET", f"{BASE_URL}/posts/1")
print("1. Successful GET — existing resource")
print_report(r)

# 2. GET nonexistent resource — 404
r = report("GET", f"{BASE_URL}/posts/99999")
print("2. GET nonexistent resource")
print_report(r)

# 3. POST with valid data — 201 Created
r = report("POST", f"{BASE_URL}/posts",
           json={"title": "New Post", "body": "Content", "userId": 1})
print("3. POST with valid data")
print_report(r)

# 4. DELETE — 200 (JSONPlaceholder returns 200, some APIs return 204)
r = report("DELETE", f"{BASE_URL}/posts/1")
print("4. DELETE a resource")
print_report(r)

# 5. GET invalid endpoint — 404
r = report("GET", f"{BASE_URL}/invalidendpoint")
print("5. GET an invalid/unknown endpoint")
print_report(r)

# 6. GET nested resource — 200
r = report("GET", f"{BASE_URL}/users/1/todos")
print("6. GET nested resource (user's todos)")
print_report(r)

print("Key insight: The status code tells you WHAT happened.")
print("The response body tells you WHY (for errors) or WHAT (for successes).")
