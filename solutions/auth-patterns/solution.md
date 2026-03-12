# Auth Pattern Recognition — Reference Solution

## Part 1 — API Authentication Analysis

### OpenAI API

| Question | Answer |
|----------|--------|
| Auth method | API Key (Bearer token) |
| Where it goes | `Authorization` request header |
| Header format | `Authorization: Bearer sk-...` |
| Without auth | `401 Unauthorized` with JSON error: `{"error": {"message": "No API key provided."}}` |

**How it works:** You include your API key in every request header. OpenAI's servers validate the key and charge usage to your account.

---

### GitHub REST API

| Question | Answer |
|----------|--------|
| Auth method | Personal Access Token (PAT) or OAuth token |
| Where it goes | `Authorization` request header |
| Header format | `Authorization: Bearer ghp_...` (modern) or `token ghp_...` (legacy) |
| Recommended header | `Authorization: Bearer <token>` + `X-GitHub-Api-Version: 2022-11-28` |
| Without auth on public endpoints | `200 OK` — public data is accessible, but rate-limited to **60 req/hour** |
| Without auth on private endpoints | `401 Unauthorized` with `"Requires authentication"` |

**Key difference from OpenAI:** GitHub has a two-tier system — some endpoints work without auth (public repos, user profiles) but at lower rate limits. Private repos and user-specific actions require auth.

---

## Common Authentication Patterns in REST APIs

| Pattern | Header | Value Format | Common Use |
|---------|--------|--------------|------------|
| **Bearer Token** | `Authorization` | `Bearer <token>` | OAuth 2.0, JWTs, API keys (OpenAI, GitHub) |
| **API Key (custom header)** | `X-API-Key` | `<key>` | Many public APIs, simpler services |
| **Basic Auth** | `Authorization` | `Basic base64(user:pass)` | Legacy systems, some internal APIs |
| **Query parameter** | `?api_key=<key>` | key=value in URL | Some public APIs, **avoid for sensitive keys** |

---

## Security Rule: Never Put API Keys in URLs

Putting credentials in query parameters (`?api_key=abc123`) is a security risk because:
- URLs appear in server logs (every hop between you and the server logs the full URL)
- URLs get stored in browser history
- URLs are often copied and shared by mistake

**Always use headers for credentials.**

---

## What Happens Without Auth (Examples)

```bash
# Public endpoint — works without auth, returns 200
curl https://api.github.com/users/octocat

# Private endpoint — returns 401 without auth
curl https://api.github.com/user

# With auth token — returns 200
curl -H "Authorization: Bearer ghp_yourtoken" https://api.github.com/user
```
