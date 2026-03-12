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
    # TODO: Print the status code and total header count
    # TODO: Print Content-Type (why it matters: tells receiver how to parse body)
    # TODO: Print Content-Length (or "Not specified" if missing)
    # TODO: Print any caching headers: Cache-Control, ETag, Last-Modified
    # TODO: Print any rate-limiting headers: X-RateLimit-Limit, X-RateLimit-Remaining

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
# TODO: Print the status code
# TODO: From the response JSON, print the json body that was echoed back
# TODO: Print our custom X-Student-Name header from the echoed headers
