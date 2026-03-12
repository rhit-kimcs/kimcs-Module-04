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

# ============================================================
# STEP 2: READ — GET the created todo by ID
# Expected: 200 OK
# ============================================================
# TODO: GET /todos/<id> using the id from step 1
# TODO: Print the status code and the title

print("\nStep 2: READ")
# Your code here

# ============================================================
# STEP 3: UPDATE — PATCH to mark completed
# Expected: 200 OK
# ============================================================
# TODO: PATCH /todos/<id> with body: {"completed": True}
# TODO: Print the status code and the updated completed field

print("\nStep 3: UPDATE (PATCH)")
# Your code here

# ============================================================
# STEP 4: READ AGAIN — verify the update
# ============================================================
print("\nStep 4: READ AGAIN (verify)")
# TODO: GET /todos/<id> again, print completed field

# ============================================================
# STEP 5: DELETE
# Expected: 200 OK or 204 No Content
# ============================================================
print("\nStep 5: DELETE")
# TODO: DELETE /todos/<id>

# ============================================================
# STEP 6: VERIFY DELETION — GET should return 404 (or sandbox behavior)
# ============================================================
print("\nStep 6: VERIFY DELETION")
# TODO: GET /todos/<id> again
# TODO: Print the status and handle both 404 (real delete) and 200 (sandbox behavior)
