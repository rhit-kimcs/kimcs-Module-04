# Documentation Scavenger Hunt — Reference Solution

## Part 1 — GitHub REST API Documentation Findings

| Question | Answer |
|----------|--------|
| Endpoint for listing a user's public repos | `GET /users/{username}/repos` |
| Query param to sort | `?sort=created` (options: created, updated, pushed, full_name) |
| Direction param | `?direction=desc` (or asc) |
| Rate limit without auth | **60 requests per hour** per IP |
| Rate limit with auth | **5,000 requests per hour** per user |
| Recommended Accept header | `application/vnd.github+json` |
| API version header | `X-GitHub-Api-Version: 2022-11-28` |
| Where I found it | docs.github.com/en/rest/repos/repos → "List repositories for a user" |

## How I Found It

1. Navigated to `docs.github.com/en/rest`
2. Used the left sidebar → REST API → Repositories → List repositories for a user
3. The endpoint signature shows `GET /users/{username}/repos` with query parameter table
4. Rate limits are documented under "REST API → Rate limiting for the REST API"

## Part 2 — Key Takeaways from Reading API Docs

1. **Path parameters** (`{username}`) are required — they go in the URL path itself
2. **Query parameters** (`?sort=stars`) are optional filters — they go after the `?`
3. **Headers** like `Accept` and `X-GitHub-Api-Version` go in every request for best compatibility
4. **Rate limits** vary by auth state — always check, especially for data pipelines

## Sample Authenticated Request (from docs)

```bash
curl -L \
  -H "Accept: application/vnd.github+json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "X-GitHub-Api-Version: 2022-11-28" \
  https://api.github.com/users/OWNER/repos?sort=stars&direction=desc&per_page=5
```
