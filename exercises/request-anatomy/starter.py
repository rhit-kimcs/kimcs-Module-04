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
    # TODO: print all request headers
    # TODO: print request body (if any)

    print(f"\n--- RESPONSE ---")
    # TODO: print status code + reason
    # TODO: print elapsed time in ms
    # TODO: print key response headers
    # TODO: print response body (pretty-printed)

# ============================================================
# Make 3 requests and display their anatomy
# ============================================================

print_separator("REQUEST 1: GET /users/1")
# TODO: Make the request and call display_anatomy()

print_separator("REQUEST 2: POST /posts")
# TODO: POST with json body {"title": "...", "body": "...", "userId": 1}
# TODO: call display_anatomy()

print_separator("REQUEST 3: PATCH /posts/1")
# TODO: PATCH with json body {"title": "Updated Title"}
# TODO: call display_anatomy()
