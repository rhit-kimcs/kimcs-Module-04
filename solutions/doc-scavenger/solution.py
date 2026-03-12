"""
Exercise: Documentation Scavenger Hunt
Module 4 — REST API Fundamentals
Lesson 8 — Practice Exercise (Python portion)
Estimated time: 20 minutes for this script

Objective: Use what you learned from reading GitHub's API docs to make a real request,
and print the rate limit info from response headers.
"""

import requests

# GitHub API endpoint for listing a user's repos, sorted by stars (most starred first)
url = "https://api.github.com/users/google/repos"
params = {
    "sort": "stars",
    "direction": "desc",
    "per_page": 3,
}
headers = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2022-11-28",
    # Note: No Authorization header — this is a public endpoint.
    # Without auth you're limited to 60 requests/hour.
    # With auth (Bearer token) you get 5,000/hour.
}

print("Google's 3 Most-Starred Public Repos\n")

try:
    response = requests.get(url, params=params, headers=headers, timeout=10)

    if response.status_code == 403:
        # Rate limited — show the reset time
        reset_time = response.headers.get("X-RateLimit-Reset", "unknown")
        print(f"Rate limited (403). Resets at Unix timestamp: {reset_time}")
        print("Add a GitHub token to Authorization: Bearer <token> for 5,000 req/hour")
    elif response.status_code != 200:
        print(f"Unexpected status: {response.status_code}")
        print(response.text[:200])
    else:
        repos = response.json()

        for i, repo in enumerate(repos, 1):
            name        = repo["name"]
            description = repo.get("description") or "(no description)"
            stars       = repo["stargazers_count"]
            language    = repo.get("language") or "Unknown"

            # Truncate long descriptions
            if len(description) > 80:
                description = description[:77] + "..."

            print(f"  {i}. {name}")
            print(f"     ⭐ {stars:,} stars  |  Language: {language}")
            print(f"     {description}")
            print()

        # Rate limit info from response headers
        # These headers tell you how many API calls you have left
        limit     = response.headers.get("X-RateLimit-Limit", "?")
        remaining = response.headers.get("X-RateLimit-Remaining", "?")
        used      = response.headers.get("X-RateLimit-Used", "?")

        print(f"  Rate Limit Status:")
        print(f"    Limit:     {limit} requests/hour")
        print(f"    Used:      {used}")
        print(f"    Remaining: {remaining}")
        if int(remaining) < 10:
            print(f"    ⚠️  Running low! Add a GitHub token for 5,000/hour.")

except requests.RequestException as e:
    print(f"Request failed: {e}")
    print("Check your network connection.")
