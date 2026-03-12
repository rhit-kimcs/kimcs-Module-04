# Design Critic: Evaluate API URIs — Reference Solution

## Part 1 — URI Evaluation

| URI | Method | Verdict | Issue | Corrected Version |
|-----|--------|---------|-------|------------------|
| `/getAllUsers` | GET | ❌ Bad | Verb in URI — REST uses HTTP method to express the action, not the URL | `GET /users` |
| `/users` | POST | ✅ Good | Clean noun, correct method for creating a resource | — |
| `/user/5` | GET | ❌ Bad | Singular noun — collection resources should be plural | `GET /users/5` |
| `/removeProduct?id=12` | DELETE | ❌ Bad | Two problems: verb in URI AND ID in query param instead of path | `DELETE /products/12` |
| `/products?category=electronics&sort=price` | GET | ✅ Good | Plural noun, filters as query params, no verbs | — |
| `/updateUser/5` | PUT | ❌ Bad | Verb in URI — the method (PUT) already says "update" | `PUT /users/5` |
| `/users/5/orders` | GET | ✅ Good | Nested resource expressing a relationship — well-structured | — |
| `/users/5/orders/10/items/3/reviews/1/replies` | GET | ❌ Bad | Too deeply nested (6 levels) — becomes hard to read, maintain, and cache | `GET /reviews/1/replies` or `GET /replies?review_id=1` |

---

### Detailed Explanations

**`/getAllUsers` → `GET /users`**
The HTTP method (GET) already conveys the intent. Adding a verb to the URL is redundant and breaks the REST convention that URIs identify *resources*, not *actions*. Every resource collection should be a noun in plural form.

**`/user/5` → `GET /users/5`**
REST convention: collections use the plural form (`/users`), and individual items within that collection are accessed via `/users/{id}`. Using singular breaks the consistency that makes APIs predictable.

**`/removeProduct?id=12` → `DELETE /products/12`**
Two violations here: (1) the verb "remove" belongs in the HTTP method, not the URL; (2) the resource ID belongs in the URL path, not a query parameter. Query parameters are for filtering a collection (`?category=electronics`), not for identifying a specific resource.

**`/updateUser/5` → `PUT /users/5`**
PUT and PATCH already communicate "update this resource." The URL should only tell you *which* resource — the method tells you *what to do* with it.

**`/users/5/orders/10/items/3/reviews/1/replies`**
Nesting more than 2-3 levels deep creates URLs that are fragile (changing the nesting structure breaks all clients), hard to cache, and painful to read. The fix: flatten by treating `replies` as its own resource with a filter parameter.

---

## Part 2 — Recipe Manager API Design

**Domain:** A recipe management application (users can browse, create, and save recipes)

### Resources

- **Recipes** — the main resource
- **Ingredients** — associated with recipes
- **Categories** — tags for organizing recipes (vegetarian, dessert, etc.)
- **Users** — accounts that can save and create recipes

### Endpoints

| Method | URI | Description |
|--------|-----|-------------|
| `GET` | `/recipes` | List all recipes |
| `GET` | `/recipes?cuisine=italian&max_time=30` | Filter recipes by cuisine and prep time |
| `POST` | `/recipes` | Create a new recipe |
| `GET` | `/recipes/{id}` | Get a specific recipe |
| `PUT` | `/recipes/{id}` | Replace a recipe |
| `PATCH` | `/recipes/{id}` | Update specific fields of a recipe |
| `DELETE` | `/recipes/{id}` | Delete a recipe |
| `GET` | `/recipes/{id}/ingredients` | List all ingredients for a recipe |
| `POST` | `/recipes/{id}/ingredients` | Add an ingredient to a recipe |
| `GET` | `/categories` | List all recipe categories |
| `GET` | `/categories/{id}/recipes` | All recipes in a category |
| `GET` | `/users/{id}/saved-recipes` | Recipes saved by a specific user |
| `POST` | `/users/{id}/saved-recipes` | Save a recipe to a user's collection |
| `DELETE` | `/users/{id}/saved-recipes/{recipe_id}` | Unsave a recipe |

### URI Design Notes

- All collections are plural nouns: `/recipes`, `/categories`, `/users`
- IDs go in the path: `/recipes/{id}`, not `/recipes?id=123`
- Filtering uses query params: `/recipes?cuisine=italian&max_time=30`
- Related resources nest at most 2 levels: `/recipes/{id}/ingredients` ✓
- No verbs in URIs — the HTTP method carries the action
