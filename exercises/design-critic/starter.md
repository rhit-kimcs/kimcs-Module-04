# Design Critic: Evaluate API URIs — Your Response

**Exercise:** Design Critic
**Module:** 4 — REST API Fundamentals
**Lesson:** 2
**Estimated time:** 25 minutes

## Objective

Evaluate 8 URIs against REST conventions, then design your own API for a recipe manager.

## REST URI Rules (from the lesson)

1. Use nouns, not verbs — HTTP methods express the action
2. Use plural nouns for collections: `/users`, not `/user`
3. Resource IDs go in the path: `/users/5`, not `?id=5`
4. Query params are for filtering: `/products?category=electronics`
5. Nest at most 2-3 levels: `/users/5/orders` ✓, `/a/b/c/d/e/f` ✗

---

## Part 1 — Evaluate These URIs

For each URI: say Good or Bad, explain what's wrong (if bad), and write the corrected version.

| URI | Method | Good or Bad? | Issue (if bad) | Corrected Version |
|-----|--------|-------------|----------------|------------------|
| `/getAllUsers` | GET | | | |
| `/users` | POST | | | |
| `/user/5` | GET | | | |
| `/removeProduct?id=12` | DELETE | | | |
| `/products?category=electronics&sort=price` | GET | | | |
| `/updateUser/5` | PUT | | | |
| `/users/5/orders` | GET | | | |
| `/users/5/orders/10/items/3/reviews/1/replies` | GET | | | |

---

## Part 2 — Design a Recipe Manager API

Design a REST API for a recipe manager app. Include resources for at least: recipes, ingredients, categories.

**Endpoints table (minimum 8 endpoints):**

| Method | URI | Description |
|--------|-----|-------------|
| | | |
| | | |
| | | |
| | | |
| | | |
| | | |
| | | |
| | | |

**Design notes:** _(Explain any interesting decisions — why you nested some resources, how you handle filtering, etc.)_

>
