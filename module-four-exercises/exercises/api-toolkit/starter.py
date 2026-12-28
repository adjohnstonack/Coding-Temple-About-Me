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
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

        if default_headers:
            self.session.headers.update(default_headers)

    def _url(self, path: str) -> str:
        """Combine base_url with a path."""
        return f"{self.base_url}/{path.lstrip('/')}"
    def _request(self, method, path, **kwargs):
        response = self.session.request(method, self._url(path), **kwargs)
        response.raise_for_status()
        return response    
        
    def get(self, path: str, **kwargs):
        return self._request("GET", path, **kwargs)

    def post(self, path: str, **kwargs):
        return self._request("POST", path, **kwargs)

    def patch(self, path: str, **kwargs):
        return self._request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs):
        return self._request("DELETE", path, **kwargs)


# ============================================================
# TODO: Implement JSONPlaceholderClient extending APIClient
# ============================================================
class JSONPlaceholderClient(APIClient):
    """Client for https://jsonplaceholder.typicode.com"""

    def __init__(self):
        super().__init__(
            "https://jsonplaceholder.typicode.com",
            {"Accept": "application/json"}
        )

    def get_user(self, user_id: int) -> dict:
        """Fetch a single user by ID."""
        response = self.get(f"/users/{user_id}")
        return response.json()

    def get_user_posts(self, user_id: int) -> list:
        """Fetch all posts for a specific user."""
        response = self.get("/posts", params={"userId": user_id})
        return response.json()

    def create_post(self, user_id: int, title: str, body: str) -> dict:
        """Create a new post (simulated). Returns the created post dict."""
        post_data = {
            "userId": user_id,
            "title": title,
            "body": body
        }

        response = self.post("/posts", json=post_data)
        return response.json()

    def search_posts(self, query: str) -> list:
        """
        Client-side filter: fetch all posts and return those whose title
        contains `query` (case-insensitive).
        """
        response = self.get("/posts")
        posts = response.json()

        matches = []

        for post in posts:
            if query.lower() in post["title"].lower():
                matches.append(post)

        return matches


# ============================================================
# Demo (runs when you execute this file)
# ============================================================
if __name__ == "__main__":
    client = JSONPlaceholderClient()

    # TODO: Get user 5's profile and print name, email, city
    print("1. User 5 profile:")
    user = client.get_user(5)

    print("Name:", user["name"])
    print("Email:", user["email"])
    print("City:", user["address"]["city"])

    # TODO: Get user 5's posts and print count + first title
    print("\n2. User 5's posts:")
    posts = client.get_user_posts(5)

    print("Number of posts:", len(posts))

    if posts:
        print("First post title:", posts[0]["title"])

    # TODO: Create a post and print its id and title
    print("\n3. Create a new post:")
    new_post = client.create_post(
        5,
        "My API Test",
        "This is my test post using Python."
    )

    print("Post ID:", new_post["id"])
    print("Post title:", new_post["title"])

    # TODO: Search posts for keyword "qui" and print count + first 3 titles
    print("\n4. Search posts for 'qui':")
    matches = client.search_posts("qui")

    print("Number of matches:", len(matches))

    print("First 3 matching titles:")
    for post in matches[:3]:
        print(post["title"])

    # Expected output:
    # 1. User 5 profile:
    #    Name:  Chelsey Dietrich
    #    Email: Lucio_Hettinger@annie.ca
    #    City:  Roscoeview
    # ...