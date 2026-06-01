"""
Exercise: Header Inspector
Module 4 — REST API Fundamentals
Lesson 6 — Practice Exercise
Estimated time: 30 minutes

Objective: Read and interpret HTTP response headers from real API calls.
Headers carry metadata about the request/response — they're the "envelope."
"""

import requests

# ============================================================
# PART 1: Inspect headers from 3 endpoints
# ============================================================

endpoints = [
    ("https://jsonplaceholder.typicode.com/posts/1", "JSONPlaceholder /posts/1"),
    ("https://jsonplaceholder.typicode.com/users/1", "JSONPlaceholder /users/1"),
    ("https://httpbin.org/get",                       "httpbin /get"),
]

print("PART 1: Response header inspection\n")

for url, label in endpoints:
    print(f"  Endpoint: {label}")

    # TODO: Make a GET request to url (use timeout=10)
    response = requests.get(url, timeout=10)
    # TODO: Print the status code and total header count
    print(f"Status code: {response.status_code}")
    print(f"Total headers: {len(response.headers)}")
    # TODO: Print Content-Type (why it matters: tells receiver how to parse body)
    print(f"Content-Type: {response.headers.get('Content-Type', 'Not specified')}")
    # TODO: Print Content-Length (or "Not specified" if missing)
    print(f"Content-Length: {response.headers.get('Content-Length', 'Not specified')}")
    # TODO: Print any caching headers: Cache-Control, ETag, Last-Modified
    print(f"Cache-Control: {response.headers.get('Cache-Control', 'Not specified')}")
    print(f"ETag: {response.headers.get('ETag', 'Not specified')}")
    print(f"Last-Modified: {response.headers.get('Last-Modified', 'Not specified')}")
    # TODO: Print any rate-limiting headers: X-RateLimit-Limit, X-RateLimit-Remaining
    print(f"X-RateLimit-Limit: {response.headers.get('X-RateLimit-Limit', 'Not specified')}")
    print(f"X-RateLimit-Remaining: {response.headers.get('X-RateLimit-Remaining', 'Not specified')}")

    print()  # blank line between endpoints

# ============================================================
# PART 2: POST to httpbin.org with a custom header
# httpbin echoes back everything it received — great for testing
# ============================================================

print(f"\nPART 2: POST to httpbin.org with custom header\n")

# TODO: POST to "https://httpbin.org/post" with:
#   - json body: {"message": "Hello!", "exercise": "Header Inspector"}
#   - custom header: X-Student-Name with your name
#   - timeout=10
response = requests.post(
    "https://httpbin.org/post",
    json={"message": "Hello!", "exercise": "Header Inspector"},
    headers={"X-Student-Name": "Your Name Here"},
    timeout=10
)
# TODO: Print the status code
print(f"Status code: {response.status_code}")
# TODO: From the response JSON, print the json body that was echoed back
print(f"JSON body: {response.json()}")
# TODO: Print our custom X-Student-Name header from the echoed headers
print(f"X-Student-Name: {response.headers.get('X-Student-Name', 'Not specified')}")
