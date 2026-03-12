"""
Exercise: Status Code Detective
Module 4 — REST API Fundamentals
Lesson 4 — Practice Exercise
Estimated time: 25 minutes

Objective: Observe real HTTP status codes by triggering each one intentionally.

Status code families:
  2xx — Success    (200 OK, 201 Created, 204 No Content)
  4xx — Client Error (400 Bad Request, 401 Unauthorized, 404 Not Found)
  5xx — Server Error (500 Internal Server Error)
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# ============================================================
# BONUS: Write a reusable report() function first
# It should: make a request, determine the status category, return a report dict
# ============================================================
# TODO: Implement report(method, url, **kwargs) → dict
# The dict should have: method, url, status, category (2xx/4xx/5xx), description
def report(method, url, **kwargs):
    """Make a request and return a formatted report."""
    # TODO: implement
    pass

def print_report(r):
    """Print a formatted report dict."""
    # TODO: implement
    pass

# ============================================================
# Make 6 requests and report each
# ============================================================

print("Status Code Detective\n")

# 1. Successful GET (200)
print("1. Successful GET /posts/1")
# TODO: call report() and print_report()

# 2. Nonexistent resource (404)
print("\n2. GET /posts/99999 (nonexistent)")
# TODO

# 3. POST with valid data (201)
print("\n3. POST /posts with valid data")
# TODO

# 4. DELETE (200)
print("\n4. DELETE /posts/1")
# TODO

# 5. Invalid endpoint (404)
print("\n5. GET /invalidendpoint")
# TODO

# 6. Nested resource (200)
print("\n6. GET /users/1/todos")
# TODO

# Expected output example:
#   GET    https://jsonplaceholder.typicode.com/posts/1
#          200  ✅ Success
#          OK — request succeeded, resource returned
