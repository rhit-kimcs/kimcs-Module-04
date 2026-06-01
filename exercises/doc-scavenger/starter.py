"""
Exercise: Documentation Scavenger Hunt (Python portion)
Module 4 — REST API Fundamentals
Lesson 8 — Practice Exercise

Complete starter.md first, then implement this script using what you found.
"""

import requests

# Using the GitHub API endpoint you found in the docs:
# List Google's 3 most-starred public repos

# TODO: Build the URL and params based on what you found in the docs
# Endpoint: GET https://api.github.com/users/google/repos
# Params: sort by stars, descending, limit to 3
url = "https://api.github.com/users/google/repos"
params = {
    "sort": "stars",
    "direction": "desc",
    "limit": 3
}

# TODO: Add the recommended Accept header from the docs
headers = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
}

# TODO: Make the request with timeout=10
response = requests.get(url, params=params, headers=headers, timeout=10)

# TODO: Handle rate limiting (403 status) gracefully
if response.status_code == 403:
    print("Rate limited")
    print(response.headers.get("X-RateLimit-Reset", "Unknown"))

# TODO: For each repo, print:
#   - Repository name
#   - Description (or "(no description)" if None)
#   - Star count (formatted with commas: f"{stars:,}")
#   - Primary language
for repo in response.json():
    print(f"Repository name: {repo['name']}")
    print(f"Description: {repo.get('description', '(no description)')}")
    print(f"Star count: {repo['stargazers_count']}")
    print(f"Primary language: {repo.get('language', 'Unknown')}")

# TODO: Print the rate limit info from response headers:
#   X-RateLimit-Limit, X-RateLimit-Remaining
print(f"X-RateLimit-Limit: {response.headers.get('X-RateLimit-Limit', 'Unknown')}")
print(f"X-RateLimit-Remaining: {response.headers.get('X-RateLimit-Remaining', 'Unknown')}")

print("Google's 3 Most-Starred Repos\n")
# Your code here
