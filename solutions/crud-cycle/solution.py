"""
Exercise: The Full CRUD Cycle
Module 4 — REST API Fundamentals
Lesson 3 — Practice Exercise
Estimated time: 30 minutes

Objective: Perform a complete Create → Read → Update → Read → Delete lifecycle
against a REST API. Understand how each HTTP method maps to a database operation.

IMPORTANT NOTE about JSONPlaceholder:
JSONPlaceholder is a sandbox API — it SIMULATES create/update/delete operations
by returning realistic responses, but it doesn't actually persist data.
- POST returns the created resource (with a fake id)
- PATCH/PUT return the updated resource
- DELETE returns 200 with an empty body
- If you GET a "created" resource, you'll get the original, not your created one
This is fine for learning — the responses show you exactly what real APIs return.
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def log(step, method, url, status, description):
    """Print a formatted log line for each API call."""
    print(f"  {step}. [{method:<6}] {url:<45} → {status}  {description}")

print("Complete CRUD Resource Lifecycle\n")
print(f"  {'Step':<4} {'Method':<8} {'URI':<45} {'Status':<8} {'Description'}")
print("  " + "-" * 90)

# ============================================================
# STEP 1: CREATE — POST a new todo
# POST creates a new resource. The body contains the new resource's data.
# A successful create returns 201 Created (not 200 OK).
# ============================================================
new_todo = {
    "title": "Complete Module 4",
    "completed": False,
    "userId": 1
}
response = requests.post(f"{BASE_URL}/todos", json=new_todo)
created_todo = response.json()
todo_id = created_todo.get("id", 201)  # JSONPlaceholder returns 201 as the id
log("1", "POST", "/todos", response.status_code, f"Created todo with id={todo_id}")

# ============================================================
# STEP 2: READ — GET the created todo
# GET retrieves a resource by its ID. Returns 200 OK with the resource body.
# JSONPlaceholder simulates creation but doesn't persist it — id=201 doesn't exist,
# so fall back to a real id (1) to demonstrate the GET pattern.
# ============================================================
read_id = todo_id if todo_id <= 200 else 1
response = requests.get(f"{BASE_URL}/todos/{read_id}")
title = response.json().get('title', '')[:30]
log("2", "GET", f"/todos/{read_id}", response.status_code, f"Retrieved: '{title}...'")

# ============================================================
# STEP 3: UPDATE — PATCH to mark completed
# PATCH partially updates a resource — only the fields you send are changed.
# PUT would replace the entire resource.
# ============================================================
response = requests.patch(
    f"{BASE_URL}/todos/{read_id}",
    json={"completed": True}
)
updated = response.json()
log("3", "PATCH", f"/todos/{read_id}", response.status_code, f"completed → {updated.get('completed')}")

# ============================================================
# STEP 4: READ AGAIN — verify the update
# ============================================================
response = requests.get(f"{BASE_URL}/todos/{read_id}")
log("4", "GET", f"/todos/{read_id}", response.status_code, "Verified current state")

# ============================================================
# STEP 5: DELETE — remove the resource
# DELETE removes the resource. A successful delete returns 200 (or 204 No Content).
# ============================================================
response = requests.delete(f"{BASE_URL}/todos/{read_id}")
log("5", "DELETE", f"/todos/{read_id}", response.status_code, "Resource deleted")

# ============================================================
# STEP 6: VERIFY DELETION — GET on deleted resource
# After deletion, a GET should return 404 Not Found.
# Always handle this — don't assume the resource still exists.
# ============================================================
response = requests.get(f"{BASE_URL}/todos/{read_id}")
if response.status_code == 404:
    log("6", "GET", f"/todos/{read_id}", response.status_code, "Resource confirmed gone (404)")
elif response.status_code == 200:
    log("6", "GET", f"/todos/{read_id}", response.status_code,
        "Sandbox returned original (JSONPlaceholder doesn't actually delete)")
else:
    log("6", "GET", f"/todos/{read_id}", response.status_code, f"Unexpected: {response.text[:50]}")

print("\nCRUD cycle complete.")
print("\nHTTP Method → CRUD mapping:")
print("  POST   → Create  (returns 201 Created)")
print("  GET    → Read    (returns 200 OK)")
print("  PUT    → Update  (replace entire resource, returns 200)")
print("  PATCH  → Update  (partial update, returns 200)")
print("  DELETE → Delete  (returns 200 or 204 No Content)")
