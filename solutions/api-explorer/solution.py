"""
Exercise: API Explorer
Module 4 — REST API Fundamentals
Lesson 1 — Practice Exercise
Estimated time: 30 minutes

Objective: Make your first real API calls using the requests library.
We're using JSONPlaceholder — a free, fake REST API perfect for learning and testing.
Base URL: https://jsonplaceholder.typicode.com
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# ============================================================
# TASK 1: GET all users
# GET requests retrieve data — no body, no side effects.
# The URL identifies WHAT you want; the method identifies HOW you want it.
# ============================================================
print("=" * 55)
print("TASK 1: GET all users")
print("=" * 55)

response = requests.get(f"{BASE_URL}/users")
print(f"Status: {response.status_code}")
print(f"Users found: {len(response.json())}\n")

for user in response.json():
    print(f"  {user['name']:<30} {user['email']}")

# ============================================================
# TASK 2: GET posts by a specific user (query parameter)
# Query parameters (?key=value) filter the results on the server side.
# ?userId=3 says "only return posts belonging to user 3"
# ============================================================
print(f"\n{'=' * 55}")
print("TASK 2: GET posts by user #3 (?userId=3)")
print("=" * 55)

# You can build query params in the URL string, or pass them as a dict (cleaner):
response = requests.get(f"{BASE_URL}/posts", params={"userId": 3})
posts = response.json()
print(f"Status: {response.status_code}")
print(f"Posts found for user 3: {len(posts)}")
for post in posts[:3]:  # show first 3
    print(f"  Post {post['id']}: {post['title'][:50]}...")

# ============================================================
# TASK 3: GET comments on a specific post (nested resource)
# REST APIs often use nested URLs to express relationships:
# /posts/1/comments = "the comments that belong to post 1"
# ============================================================
print(f"\n{'=' * 55}")
print("TASK 3: GET comments on post #1 (/posts/1/comments)")
print("=" * 55)

response = requests.get(f"{BASE_URL}/posts/1/comments")
comments = response.json()
print(f"Status: {response.status_code}")
print(f"Comments on post 1: {len(comments)}")
for comment in comments[:2]:  # show first 2
    print(f"  {comment['email']}: {comment['body'][:60]}...")

# ============================================================
# TASK 4: POST a new post (CREATE)
# POST sends data TO the server to create a new resource.
# The body (json=...) is the data for the new resource.
# JSONPlaceholder simulates this — it returns a realistic response
# but doesn't actually persist the data (it's a sandbox API).
# ============================================================
print(f"\n{'=' * 55}")
print("TASK 4: POST a new post (simulated create)")
print("=" * 55)

new_post = {
    "title": "Learning REST APIs at Coding Temple",
    "body": "Making my first POST request! It worked.",
    "userId": 1
}

response = requests.post(f"{BASE_URL}/posts", json=new_post)
created = response.json()
print(f"Status: {response.status_code}")
print(f"Created post id: {created['id']}")
print(f"Title: {created['title']}")
print(f"Note: JSONPlaceholder always returns id=101 for new posts — it's a sandbox, not real storage.")
