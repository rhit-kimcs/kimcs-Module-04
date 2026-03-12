# Module 4 Project — Part 2 Solution: Study Tracker API Design

**Author:** Module 4 Solution
**Date:** 2026-03-11

---

## The App: Study Tracker

A REST API for a "Study Tracker" app. Students can log study sessions, set weekly goals per course, and view progress summaries.

---

## Section 1 — Resources

| Resource | Key Attributes |
|----------|---------------|
| Student | id, name, email, created_at |
| Course | id, name, description, created_at |
| Study Session | id, student_id, course_id, duration_minutes, notes, studied_at |
| Goal | id, student_id, course_id, target_hours_per_week, created_at |

---

## Section 2 — Relationships

- **Student ↔ Course**: Many-to-many. A student can study many courses; a course can be studied by many students. The relationship is implicit through Study Sessions and Goals.
- **Student ↔ Study Session**: One-to-many. A student can have many study sessions; each session belongs to exactly one student.
- **Course ↔ Study Session**: One-to-many. A course can appear in many study sessions; each session is tied to one course.
- **Student ↔ Goal**: One-to-many. A student can have one goal per course (enforced by a unique constraint on student_id + course_id).

---

## Section 3 — Endpoints

| Method | URI | Description | Auth Required? |
|--------|-----|-------------|----------------|
| GET | /courses | List all available courses | No |
| POST | /courses | Create a new course | Yes (admin) |
| GET | /courses/{id} | Get a specific course | No |
| GET | /students/{id} | Get a student's profile | Yes (self) |
| GET | /students/{id}/study_sessions | List all sessions for a student | Yes (self) |
| GET | /students/{id}/progress | Summary: hours logged vs. goals | Yes (self) |
| GET | /study_sessions | List sessions (filter: ?course_id=&after=&before=) | Yes |
| POST | /study_sessions | Log a new study session | Yes |
| GET | /study_sessions/{id} | Get a specific session | Yes |
| PATCH | /study_sessions/{id} | Update a session (notes, duration) | Yes (owner) |
| DELETE | /study_sessions/{id} | Delete a session | Yes (owner) |
| GET | /goals | List goals for the authenticated student | Yes |
| POST | /goals | Create or update a weekly goal | Yes |
| DELETE | /goals/{id} | Remove a goal | Yes (owner) |

---

## Section 4 — Request/Response Schemas

### POST /study_sessions — Create a new session

**Request body:**
```json
{
  "course_id": 3,
  "duration_minutes": 90,
  "notes": "Covered chapters 4–5, reviewed REST HTTP methods.",
  "studied_at": "2026-03-11T14:00:00Z"
}
```

**Success response (201):**
```json
{
  "id": 412,
  "student_id": 7,
  "course_id": 3,
  "course_name": "AI Engineering Foundations",
  "duration_minutes": 90,
  "notes": "Covered chapters 4–5, reviewed REST HTTP methods.",
  "studied_at": "2026-03-11T14:00:00Z",
  "created_at": "2026-03-11T14:32:05Z"
}
```

### GET /students/{id}/progress

**Response (200):**
```json
{
  "student_id": 7,
  "student_name": "Alex Rivera",
  "week_start": "2026-03-09",
  "week_end": "2026-03-15",
  "courses": [
    {
      "course_id": 3,
      "course_name": "AI Engineering Foundations",
      "goal_hours_per_week": 10.0,
      "hours_logged_this_week": 6.5,
      "percent_complete": 65,
      "sessions_this_week": 4,
      "on_track": false
    },
    {
      "course_id": 5,
      "course_name": "Python for Data Science",
      "goal_hours_per_week": 5.0,
      "hours_logged_this_week": 5.0,
      "percent_complete": 100,
      "sessions_this_week": 3,
      "on_track": true
    }
  ],
  "total_hours_this_week": 11.5,
  "total_goal_hours": 15.0
}
```

---

## Section 5 — Authentication

**Auth method:** JWT (JSON Web Tokens) via `Authorization: Bearer <token>` header.

Students obtain a token by authenticating at `POST /auth/login` with their email and password. The token is valid for 24 hours and encodes the student's id and role. Tokens are verified on every protected endpoint without a database round-trip.

| Endpoint | Auth Required | Notes |
|----------|--------------|-------|
| GET /courses | No | Course catalog is public |
| POST /study_sessions | Yes | Token identifies the student; student_id is read from token, not request body |
| GET /students/{id}/progress | Yes | Users can only view their own progress; admins can view any |
| DELETE /study_sessions/{id} | Yes | Only the session owner or an admin may delete |

**Rationale:** JWT is stateless (no session store needed), scales well, and is the industry standard for REST APIs. Role claims in the token allow simple admin vs. student authorization without extra DB queries.

---

## Section 6 — Error Responses for POST /study_sessions

| Status Code | When it occurs |
|-------------|---------------|
| 201 Created | Session logged successfully |
| 400 Bad Request | Malformed JSON body or invalid field types (e.g., duration_minutes is a string) |
| 401 Unauthorized | No Authorization header provided, or token is expired/invalid |
| 404 Not Found | The specified course_id does not exist |
| 422 Unprocessable Entity | Body is valid JSON but fails business validation: duration_minutes < 1, studied_at is in the future, missing required fields |
