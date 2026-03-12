"""
Exercise: Build Your API Testing Toolkit
Module 4 — REST API Fundamentals
Lesson 10 — Practice Exercise (Python portion)
Estimated time: 40 minutes

Objective: Build a reusable API client class that you can extend for any REST API.
This pattern (base class + subclass per API) is used in production codebases.
"""

import requests

# ============================================================
# BASE API CLIENT
# A generic wrapper around the requests library.
# It handles: base URL, default headers, error checking.
# Subclass it for each specific API you consume.
# ============================================================

class APIClient:
    """
    Base class for API clients. Handles common concerns:
    - Prepends base_url to all paths
    - Sets default headers (can be overridden)
    - Raises exceptions for HTTP errors (4xx, 5xx)
    """

    def __init__(self, base_url: str, default_headers: dict = None):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        if default_headers:
            self.session.headers.update(default_headers)

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def get(self, path: str, **kwargs) -> requests.Response:
        response = self.session.get(self._url(path), **kwargs)
        response.raise_for_status()  # raises HTTPError for 4xx/5xx
        return response

    def post(self, path: str, **kwargs) -> requests.Response:
        response = self.session.post(self._url(path), **kwargs)
        response.raise_for_status()
        return response

    def patch(self, path: str, **kwargs) -> requests.Response:
        response = self.session.patch(self._url(path), **kwargs)
        response.raise_for_status()
        return response

    def delete(self, path: str, **kwargs) -> requests.Response:
        response = self.session.delete(self._url(path), **kwargs)
        response.raise_for_status()
        return response


# ============================================================
# JSONPLACEHOLDER CLIENT
# Extends APIClient with methods specific to the JSONPlaceholder API.
# ============================================================

class JSONPlaceholderClient(APIClient):
    """Client for https://jsonplaceholder.typicode.com"""

    def __init__(self):
        super().__init__(
            base_url="https://jsonplaceholder.typicode.com",
            default_headers={"Content-Type": "application/json"}
        )

    def get_user(self, user_id: int) -> dict:
        """Fetch a single user by ID."""
        return self.get(f"/users/{user_id}").json()

    def get_user_posts(self, user_id: int) -> list:
        """Fetch all posts for a specific user."""
        return self.get("/posts", params={"userId": user_id}).json()

    def create_post(self, user_id: int, title: str, body: str) -> dict:
        """Create a new post (simulated). Returns the created post."""
        return self.post("/posts", json={
            "userId": user_id,
            "title": title,
            "body": body
        }).json()

    def search_posts(self, query: str) -> list:
        """
        Client-side filtering: fetch all posts and filter by title keyword.
        A real API might support ?title_contains=query server-side.
        Client-side filtering trades simplicity for extra data transfer.
        """
        all_posts = self.get("/posts").json()
        query_lower = query.lower()
        return [p for p in all_posts if query_lower in p["title"].lower()]


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    client = JSONPlaceholderClient()

    # 1. Get user 5's profile
    print("1. User 5 profile:")
    user = client.get_user(5)
    print(f"   Name:  {user['name']}")
    print(f"   Email: {user['email']}")
    print(f"   City:  {user['address']['city']}")

    # 2. Count user 5's posts
    print("\n2. User 5's posts:")
    posts = client.get_user_posts(5)
    print(f"   Post count: {len(posts)}")
    print(f"   First post: '{posts[0]['title'][:50]}...'")

    # 3. Create a post
    print("\n3. Create a new post:")
    new_post = client.create_post(
        user_id=5,
        title="My Module 4 Capstone Post",
        body="Building API clients in Python is pretty elegant."
    )
    print(f"   Created post id: {new_post['id']}")
    print(f"   Title: {new_post['title']}")

    # 4. Search posts by keyword
    print("\n4. Search posts for keyword 'qui':")
    results = client.search_posts("qui")
    print(f"   Found {len(results)} matching posts:")
    for post in results[:3]:
        print(f"   - Post {post['id']}: {post['title']}")

    print("\nClient demo complete.")
    print("Extend JSONPlaceholderClient or APIClient for any other REST API you need.")
