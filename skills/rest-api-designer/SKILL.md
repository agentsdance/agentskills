---
name: rest-api-designer
description: Design RESTful APIs with best practices. Use when the user needs to create API endpoints, design resource structures, or plan API architecture.
---

# REST API Designer

Design clean, consistent RESTful APIs following best practices.

## REST Principles

| Principle | Description |
|-----------|-------------|
| Stateless | Each request contains all needed info |
| Resource-based | URLs represent resources, not actions |
| HTTP methods | GET, POST, PUT, PATCH, DELETE |
| Standard status codes | 200, 201, 400, 401, 404, 500 |

## URL Patterns

```
GET    /users           # List users
GET    /users/:id       # Get user
POST   /users           # Create user
PUT    /users/:id       # Replace user
PATCH  /users/:id       # Update user
DELETE /users/:id       # Delete user

GET    /users/:id/orders    # User's orders (nested)
GET    /orders?user_id=123  # Filter orders (query param)
```

## Response Format

```json
{
  "data": {
    "id": "123",
    "type": "user",
    "attributes": {
      "name": "John Doe",
      "email": "john@example.com"
    }
  },
  "meta": {
    "requestId": "abc-123"
  }
}
```

## Pagination

```json
{
  "data": [...],
  "meta": {
    "page": 1,
    "perPage": 20,
    "total": 100,
    "totalPages": 5
  },
  "links": {
    "first": "/users?page=1",
    "prev": null,
    "next": "/users?page=2",
    "last": "/users?page=5"
  }
}
```

## Error Responses

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid request data",
    "details": [
      { "field": "email", "message": "Invalid email format" }
    ]
  }
}
```

## HTTP Status Codes

| Code | Meaning | Use Case |
|------|---------|----------|
| 200 | OK | Successful GET/PUT/PATCH |
| 201 | Created | Successful POST |
| 204 | No Content | Successful DELETE |
| 400 | Bad Request | Validation error |
| 401 | Unauthorized | Auth required |
| 403 | Forbidden | No permission |
| 404 | Not Found | Resource missing |
| 500 | Server Error | Unexpected error |
