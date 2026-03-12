# Design Your Own API: Pet Adoption Service — Reference Solution

## 1. Resources

| Resource | Description | Key Attributes |
|----------|-------------|----------------|
| **Pet** | An animal available for adoption | id, name, species, breed, age, status (available/adopted/pending), shelter_id |
| **Shelter** | An organization housing pets | id, name, city, state, phone, email |
| **Adopter** | A person seeking to adopt | id, name, email, phone, address |
| **Application** | An adoption request | id, adopter_id, pet_id, status (pending/approved/denied), submitted_at |

## 2. Relationships

- **Shelter → Pet**: One-to-many (a shelter has many pets; a pet belongs to one shelter)
- **Adopter → Application**: One-to-many (an adopter can submit many applications)
- **Pet → Application**: One-to-many (a pet can have many applications, but only one approved)
- **Application links Adopter ↔ Pet**: many-to-many association with status metadata

## 3. Endpoints

| Method | URI | Description | Auth Required? |
|--------|-----|-------------|----------------|
| `GET` | `/pets` | List all available pets | No |
| `GET` | `/pets?species=dog&status=available&city=chicago` | Filter pets | No |
| `POST` | `/pets` | Create a new pet listing | Shelter staff |
| `GET` | `/pets/{id}` | Get details for a specific pet | No |
| `PATCH` | `/pets/{id}` | Update a pet (change status, etc.) | Shelter staff |
| `DELETE` | `/pets/{id}` | Remove a pet listing | Shelter staff or Admin |
| `GET` | `/shelters` | List all shelters | No |
| `GET` | `/shelters/{id}` | Get shelter details | No |
| `GET` | `/shelters/{id}/pets` | All pets at a specific shelter | No |
| `POST` | `/adopters` | Register as an adopter | No (self-registration) |
| `GET` | `/adopters/{id}` | Get adopter profile | Adopter (own) or Admin |
| `POST` | `/applications` | Submit an adoption application | Adopter account |
| `GET` | `/applications/{id}` | Get application status | Adopter (own) or Staff |
| `GET` | `/adopters/{id}/applications` | All applications by adopter | Adopter (own) or Admin |
| `PATCH` | `/applications/{id}` | Approve or deny application | Shelter staff |

## 4. Schemas

### POST /pets — Create a new pet listing

**Request body:**
```json
{
  "name": "Biscuit",
  "species": "dog",
  "breed": "Golden Retriever",
  "age_years": 3,
  "description": "Friendly and house-trained. Good with kids.",
  "shelter_id": 12
}
```

**Success response (201 Created):**
```json
{
  "id": 847,
  "name": "Biscuit",
  "species": "dog",
  "breed": "Golden Retriever",
  "age_years": 3,
  "status": "available",
  "description": "Friendly and house-trained. Good with kids.",
  "shelter": {
    "id": 12,
    "name": "Happy Paws Shelter",
    "city": "Chicago"
  },
  "created_at": "2024-03-15T14:30:00Z"
}
```

### POST /applications — Submit adoption application

**Request body:**
```json
{
  "pet_id": 847,
  "message": "We have a fenced yard and two kids who love dogs."
}
```

**Success response (201 Created):**
```json
{
  "id": 2391,
  "pet_id": 847,
  "adopter_id": 104,
  "status": "pending",
  "message": "We have a fenced yard and two kids who love dogs.",
  "submitted_at": "2024-03-15T15:00:00Z"
}
```

### GET /pets — List with pagination

**Response (200 OK):**
```json
{
  "data": [
    {
      "id": 847,
      "name": "Biscuit",
      "species": "dog",
      "breed": "Golden Retriever",
      "status": "available",
      "shelter": { "id": 12, "city": "Chicago" }
    }
  ],
  "meta": {
    "total": 234,
    "page": 1,
    "per_page": 20,
    "total_pages": 12
  }
}
```

### GET /pets/{id} — Single pet detail

**Response (200 OK):**
```json
{
  "id": 847,
  "name": "Biscuit",
  "species": "dog",
  "breed": "Golden Retriever",
  "age_years": 3,
  "status": "available",
  "description": "Friendly and house-trained.",
  "shelter": {
    "id": 12,
    "name": "Happy Paws Shelter",
    "city": "Chicago",
    "phone": "312-555-0100"
  },
  "created_at": "2024-03-15T14:30:00Z",
  "application_count": 3
}
```

## 5. Authentication

| Endpoint | Auth Required | Role Required |
|----------|--------------|---------------|
| `GET /pets`, `GET /shelters` | No | Public |
| `GET /pets/{id}`, `GET /shelters/{id}` | No | Public |
| `POST /adopters` | No | Public (self-registration) |
| `POST /applications` | Yes | Adopter |
| `GET /applications/{id}` | Yes | Adopter (own) or Staff |
| `PATCH /applications/{id}` | Yes | Shelter staff or Admin |
| `POST /pets` | Yes | Shelter staff |
| `PATCH /pets/{id}`, `DELETE /pets/{id}` | Yes | Shelter staff (own shelter) or Admin |

**Auth method:** JWT (JSON Web Tokens). Adopters and shelter staff receive a JWT on login, included as `Authorization: Bearer <token>` in protected requests.

## 6. Error Responses for POST /applications

| Status Code | When It Occurs |
|-------------|----------------|
| `201 Created` | Application submitted successfully |
| `400 Bad Request` | Missing required fields (e.g., no `pet_id`) |
| `401 Unauthorized` | No auth token provided — must be logged in to apply |
| `403 Forbidden` | Token is valid but user lacks permission (e.g., shelter staff trying to submit as adopter) |
| `404 Not Found` | The `pet_id` doesn't exist |
| `409 Conflict` | The adopter already has a pending application for this pet |
| `422 Unprocessable Entity` | The pet's status is not "available" (e.g., already adopted) |
| `500 Internal Server Error` | Unexpected server error — logged and investigated by the team |
