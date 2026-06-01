"""
Exercise: Build Your API Testing Toolkit (Python portion)
Module 4 — REST API Fundamentals
Lesson 10 — Practice Exercise
Estimated time: 40 minutes

Objective: Build a reusable API client class following the base class + subclass pattern.
"""

import requests


# ============================================================
# TODO: Implement the APIClient base class
# It should:
# - Accept base_url and optional default_headers in __init__
# - Use requests.Session() for connection reuse
# - Have get(), post(), patch(), delete() methods
# - Each method should prepend base_url to the path
# - Each method should call response.raise_for_status()
# ============================================================
class APIClient:
    """Base class for API clients. Extend this for each specific API."""

    def __init__(self, base_url: str, default_headers: dict = None):
        # TODO: implement
        self.base_url = base_url
        self.default_headers = default_headers
        self.session = requests.Session()
        if default_headers:
            self.session.headers.update(default_headers)
        self.session.headers.update({"Content-Type": "application/json"})

    def _url(self, path: str) -> str:
        """Combine base_url with a path."""
        # TODO: implement
        pass

    def get(self, path: str, **kwargs):
        # TODO: implement
        pass

    def post(self, path: str, **kwargs):
        # TODO: implement
        pass

    def patch(self, path: str, **kwargs):
        # TODO: implement
        pass

    def delete(self, path: str, **kwargs):
        # TODO: implement
        pass


# ============================================================
# TODO: Implement JSONPlaceholderClient extending APIClient
# ============================================================
class JSONPlaceholderClient(APIClient):
    """Client for https://jsonplaceholder.typicode.com"""

    def __init__(self):
        # TODO: call super().__init__ with the right base_url and headers
        pass

    def get_user(self, user_id: int) -> dict:
        """Fetch a single user by ID."""
        # TODO: implement
        pass

    def get_user_posts(self, user_id: int) -> list:
        """Fetch all posts for a specific user."""
        # TODO: implement
        pass

    def create_post(self, user_id: int, title: str, body: str) -> dict:
        """Create a new post (simulated). Returns the created post dict."""
        # TODO: implement
        pass

    def search_posts(self, query: str) -> list:
        """
        Client-side filter: fetch all posts and return those whose title
        contains `query` (case-insensitive).
        """
        # TODO: implement
        pass


# ============================================================
# Demo (runs when you execute this file)
# ============================================================
if __name__ == "__main__":
    client = JSONPlaceholderClient()

    # TODO: Get user 5's profile and print name, email, city
    print("1. User 5 profile:")

    # TODO: Get user 5's posts and print count + first title
    print("\n2. User 5's posts:")

    # TODO: Create a post and print its id and title
    print("\n3. Create a new post:")

    # TODO: Search posts for keyword "qui" and print count + first 3 titles
    print("\n4. Search posts for 'qui':")

    # Expected output:
    # 1. User 5 profile:
    #    Name:  Chelsey Dietrich
    #    Email: Lucio_Hettinger@annie.ca
    #    City:  Roscoeview
    # ...
