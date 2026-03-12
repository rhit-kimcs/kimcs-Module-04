"""
Exercise: Header Inspector
Module 4 — REST API Fundamentals
Lesson 6 — Practice Exercise
Estimated time: 30 minutes

Objective: Understand HTTP headers by reading them from real API responses.
Headers carry metadata about requests and responses — they're the "envelope"
around the message body.
"""

import requests

# ============================================================
# PART 1: Inspect response headers from 3 different endpoints
# ============================================================

endpoints = [
    ("https://jsonplaceholder.typicode.com/posts/1", "JSONPlaceholder /posts/1"),
    ("https://jsonplaceholder.typicode.com/users/1", "JSONPlaceholder /users/1"),
    ("https://httpbin.org/get",                       "httpbin /get"),
]

print("PART 1: Response header inspection\n")

for url, label in endpoints:
    print(f"  {'─' * 50}")
    print(f"  Endpoint: {label}")
    print(f"  URL: {url}")

    try:
        response = requests.get(url, timeout=10)
        headers = response.headers

        print(f"  Status: {response.status_code}")
        print(f"  Total headers: {len(headers)}")

        # Content-Type — tells you how to parse the body
        ct = headers.get("Content-Type", "Not specified")
        print(f"  Content-Type:    {ct}")
        # Why it matters: without this, you don't know if the body is JSON, HTML, or binary

        # Content-Length — size of the response body in bytes
        cl = headers.get("Content-Length", "Not specified (chunked transfer)")
        print(f"  Content-Length:  {cl}")
        # Why it matters: used by the client to know when the full response has arrived

        # Caching headers — control how long the response can be cached
        cache_control = headers.get("Cache-Control", "Not specified")
        etag = headers.get("ETag", "Not specified")
        print(f"  Cache-Control:   {cache_control}")
        print(f"  ETag:            {etag}")
        # Why it matters: proper caching reduces API load and speeds up clients

        # Rate limiting headers — show your remaining quota
        rl_limit     = headers.get("X-RateLimit-Limit", None)
        rl_remaining = headers.get("X-RateLimit-Remaining", None)
        if rl_limit:
            print(f"  Rate Limit:      {rl_remaining}/{rl_limit} remaining")
        else:
            print(f"  Rate Limit:      No rate-limit headers present")
        # Why it matters: if you hit 0, your next request returns 429 Too Many Requests

    except requests.RequestException as e:
        print(f"  Error: {e}")

    print()

# ============================================================
# PART 2: POST to httpbin.org — it echoes everything back
# httpbin is a request debugging service: whatever you send, it returns
# in the response body so you can see exactly what the server received.
# ============================================================
print(f"\n{'─' * 55}")
print("PART 2: POST to httpbin.org with custom header\n")

try:
    response = requests.post(
        "https://httpbin.org/post",
        json={"message": "Hello from Module 4!", "exercise": "Header Inspector"},
        headers={"X-Student-Name": "Your Name Here"},
        timeout=10
    )

    data = response.json()
    print(f"  Status: {response.status_code}")
    print(f"\n  What the server received:")
    print(f"  Method: {data.get('method', 'POST')}")
    print(f"  JSON body: {data.get('json')}")
    print(f"\n  Our custom header echoed back:")
    received_headers = data.get("headers", {})
    print(f"  X-Student-Name: {received_headers.get('X-Student-Name', 'not found')}")
    print(f"\n  Other headers the server saw:")
    for k, v in received_headers.items():
        if k.startswith("X-") or k in ("Content-Type", "User-Agent"):
            print(f"    {k}: {v}")

except requests.RequestException as e:
    print(f"  httpbin request failed: {e}")
    print("  (httpbin.org may be temporarily unavailable)")

print("\nKey header types:")
print("  Content-* : describe the body (type, length, encoding)")
print("  Cache-*   : control caching behavior")
print("  X-*       : custom headers (X- prefix = not part of HTTP standard)")
print("  Authorization : carry credentials for auth")
