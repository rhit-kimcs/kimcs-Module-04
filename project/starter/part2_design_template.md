# Module 4 Project — Part 2: Study Tracker API Design

**Your Name: Christopher Kim**
**Date: 5/28/2026**

---

## The App: Study Tracker

Design a REST API for a "Study Tracker" app. Students can:
- Log study sessions (course, duration, notes)
- Set study goals (target hours per course per week)
- View their progress and summaries

---

## Section 1 — Resources

List the resources your API will manage. Suggested: Students, Courses, Study Sessions, Goals.

| Resource | Key Attributes |
|----------|---------------|
| Student | id, name, email |
| Course | id, name, description |
| Study Session | id, student_id, course_id, duration, notes, studied_at |
| Goal | id, student_id, course_id, target_hours, created_at |

---

## Section 2 — Relationships

Describe how your resources relate to each other:

- Student ↔ Course: Many-to-many. 
- Student ↔ Study Session: One-to-many.
- Course ↔ Study Session: One-to-many.
- Student ↔ Goal: One-to-many.

---

## Section 3 — Endpoints

Design at least:
- Full CRUD for study_sessions (5 endpoints)
- 3+ endpoints for related resources
- 1+ filtering endpoint

| Method | URI | Description | Auth Required? |
|--------|-----|-------------|----------------|
| GET | /study_sessions | List study sessions | Yes |
| POST | /study_sessions | Log a new study session | Yes |
| GET | /study_sessions/{id} | Get a specific study session | Yes |
| PATCH | /study_sessions/{id} | Update a session | Yes |
| DELETE | /study_sessions/{id} | Delete a session | Yes |
| GET | /courses | List all available courses | No |
| GET | /courses/{id} | List course with specified id | No |
| Post | /courses | Create a new course | Yes |
| GET | /students/{id} | Get a student's profile | Yes |
| GET | /students/{id}/study_sessions | Get a student's study sessions | Yes |
| GET | /students | | |
| GET | /goals | Get the goals for a student | Yes |
| POST | /goals | Create or update a goal | Yes |
| DELETE | /goals/{id} | Remove a goal | Yes |

---

## Section 4 — Request/Response Schemas

### POST /study_sessions — Create a new session

**Request body:**
```json
{
    "course_id": 1,
    "duration": 12,
    "notes": "Completed project",
    "studied_at": "2026-01-01" 
}
```

**Success response (201):**
```json
{
    "id": 1,
    "student_id": 1,
    "course_id": 1,
    "duration": 12,
    "notes": "Completed project",
    "studied_at": "2026-01-01" 
}
```

### GET /students/{id}/progress

**Response (200):**
```json
{
    "student_id": 1,
    "student_name": "Johan Smith",
    "courses": [
        {
            "course_id": 1,
            "course_name": "Databases",
            "course_description": "Learn databases!"
        }
    ],
    "hours_completed": 2,
    "target_hours": 12
}
```

---

## Section 5 — Authentication

| Endpoint | Auth Required | Notes |
|----------|--------------|-------|
| GET /courses | No | |
| POST /study_sessions | Yes | |
| GET /students/{id}/progress | Yes | |
| DELETE /study_sessions/{id} | Yes | |

**Auth method and rationale:**
JWT is the industry standard as it is stateless and scales well. 

---

## Section 6 — Error Responses for POST /study_sessions

| Status Code | When it occurs |
|-------------|---------------|
| 201 Created | Session logged successfully |
| 400 Bad Request | Poorly formated JSON body or invalid field types |
| 401 Unauthorized | Invalid or expired token, or no authorization header given |
| 404 Not Found | Specified field does not exist |
| 422 Unprocessable Entity | Missing required fields in JSON body |
