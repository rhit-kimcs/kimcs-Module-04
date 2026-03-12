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

# TODO: Add the recommended Accept header from the docs

# TODO: Make the request with timeout=10

# TODO: Handle rate limiting (403 status) gracefully

# TODO: For each repo, print:
#   - Repository name
#   - Description (or "(no description)" if None)
#   - Star count (formatted with commas: f"{stars:,}")
#   - Primary language

# TODO: Print the rate limit info from response headers:
#   X-RateLimit-Limit, X-RateLimit-Remaining

print("Google's 3 Most-Starred Repos\n")
# Your code here
