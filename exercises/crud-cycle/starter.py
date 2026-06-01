"""
Exercise: The Full CRUD Cycle
Module 4 — REST API Fundamentals
Lesson 3 — Practice Exercise
Estimated time: 30 minutes

Objective: Perform a complete Create → Read → Update → Read → Delete lifecycle.

IMPORTANT: JSONPlaceholder is a sandbox API. POST/PATCH/DELETE return realistic
responses but don't actually save data. This is normal and expected — it lets
you practice the full lifecycle without needing a real backend.

API: https://jsonplaceholder.typicode.com/todos
"""

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Helper to print each step clearly
def log_step(step, method, path, status, note=""):
    print(f"  Step {step}: [{method}] {path}")
    print(f"           Status: {status}  {note}")

# ============================================================
# STEP 1: CREATE — POST a new todo
# Expected: 201 Created
# ============================================================
# TODO: POST to /todos with body: {"title": "Complete Module 4", "completed": False, "userId": 1}
# TODO: Print the status code and the id of the created resource

print("Full CRUD Lifecycle on /todos\n")
print("Step 1: CREATE")
# Your code here
new_todo = {
    "title": "Complete Module 4",
    "completed": False,
    "userId": 1
}
response = requests.post(f"{BASE_URL}/todos", json=new_todo)
created_todo = response.json()
todo_id = created_todo.get("id", 201) 
print(f"Status code: {response.status_code}")
print(f"ID of the created resource: {todo_id}")
log_step(1, "POST", f"/todos", response.status_code, f"Created todo with id={todo_id}")

# ============================================================
# STEP 2: READ — GET the created todo by ID
# Expected: 200 OK
# ============================================================
# TODO: GET /todos/<id> using the id from step 1
# TODO: Print the status code and the title

print("\nStep 2: READ")
# Your code here
# JSONPlaceholder doesn't persist POST — id 201 doesn't exist, so use a real id for GET
read_id = todo_id if todo_id <= 200 else 1
response = requests.get(f"{BASE_URL}/todos/{read_id}")
print(f"Status code: {response.status_code}")
title = response.json().get('title', '')[:30]
print(f"Title of the created resource: {title}")
log_step(2, "GET", f"/todos/{read_id}", response.status_code, f"Retrieved todo with title='{title}'")

# ============================================================
# STEP 3: UPDATE — PATCH to mark completed
# Expected: 200 OK
# ============================================================
# TODO: PATCH /todos/<id> with body: {"completed": True}
# TODO: Print the status code and the updated completed field

print("\nStep 3: UPDATE (PATCH)")
# Your code here
response = requests.patch(f"{BASE_URL}/todos/{read_id}", json={"completed": True})
print(f"Status code: {response.status_code}")
print(f"Updated completed field: {response.json().get('completed')}")
log_step(3, "PATCH", f"/todos/{read_id}", response.status_code, f"Updated completed field to {response.json().get('completed')}")

# ============================================================
# STEP 4: READ AGAIN — verify the update
# ============================================================
print("\nStep 4: READ AGAIN (verify)")
# TODO: GET /todos/<id> again, print completed field
response = requests.get(f"{BASE_URL}/todos/{read_id}")
print(f"Status code: {response.status_code}")
print(f"Completed field: {response.json().get('completed')}")
log_step(4, "GET", f"/todos/{read_id}", response.status_code, f"Verified completed={response.json().get('completed')}")

# ============================================================
# STEP 5: DELETE
# Expected: 200 OK or 204 No Content
# ============================================================
print("\nStep 5: DELETE")
# TODO: DELETE /todos/<id>
response = requests.delete(f"{BASE_URL}/todos/{read_id}")
print(f"Status code: {response.status_code}")
log_step(5, "DELETE", f"/todos/{read_id}", response.status_code, "Resource deleted")

# ============================================================
# STEP 6: VERIFY DELETION — GET should return 404 (or sandbox behavior)
# ============================================================
print("\nStep 6: VERIFY DELETION")
# TODO: GET /todos/<id> again
# TODO: Print the status and handle both 404 (real delete) and 200 (sandbox behavior)
response = requests.get(f"{BASE_URL}/todos/{read_id}")
print(f"Status code: {response.status_code}")
if response.status_code == 404:
    log_step(6, "GET", f"/todos/{read_id}", response.status_code, "Resource confirmed gone (404)")
elif response.status_code == 200:
    log_step(6, "GET", f"/todos/{read_id}", response.status_code,
             "Sandbox returned original (JSONPlaceholder doesn't actually delete)")
else:
    log_step(6, "GET", f"/todos/{read_id}", response.status_code, f"Unexpected: {response.text[:50]}")