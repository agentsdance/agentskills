---
name: integration-test-builder
description: Build integration tests for APIs and services. Use when the user needs to test API endpoints, database interactions, or external service integrations.
---

# Integration Test Builder

Create comprehensive integration tests for APIs and services.

## API Testing (Supertest + Jest)

```javascript
import request from 'supertest';
import app from '../src/app';
import { setupDatabase, teardownDatabase, createTestUser } from './helpers';

describe('Users API', () => {
  beforeAll(async () => {
    await setupDatabase();
  });

  afterAll(async () => {
    await teardownDatabase();
  });

  describe('POST /api/users', () => {
    it('should create a new user', async () => {
      const response = await request(app)
        .post('/api/users')
        .send({
          email: 'test@example.com',
          password: 'password123',
          name: 'Test User',
        })
        .expect('Content-Type', /json/)
        .expect(201);

      expect(response.body).toMatchObject({
        data: {
          email: 'test@example.com',
          name: 'Test User',
        },
      });
      expect(response.body.data).not.toHaveProperty('password');
    });

    it('should return 400 for invalid email', async () => {
      const response = await request(app)
        .post('/api/users')
        .send({ email: 'invalid', password: 'password123' })
        .expect(400);

      expect(response.body.error.code).toBe('VALIDATION_ERROR');
    });
  });

  describe('GET /api/users/:id', () => {
    it('should return user with valid auth', async () => {
      const { user, token } = await createTestUser();

      const response = await request(app)
        .get(`/api/users/${user.id}`)
        .set('Authorization', `Bearer ${token}`)
        .expect(200);

      expect(response.body.data.id).toBe(user.id);
    });

    it('should return 401 without auth', async () => {
      await request(app)
        .get('/api/users/1')
        .expect(401);
    });
  });
});
```

## Database Integration Tests

```javascript
import { PrismaClient } from '@prisma/client';
import { createUser, getUser } from '../src/services/user';

const prisma = new PrismaClient();

describe('User Service', () => {
  beforeEach(async () => {
    await prisma.user.deleteMany();
  });

  afterAll(async () => {
    await prisma.$disconnect();
  });

  it('should create and retrieve user', async () => {
    const created = await createUser({
      email: 'test@example.com',
      name: 'Test',
    });

    const retrieved = await getUser(created.id);

    expect(retrieved).toMatchObject({
      email: 'test@example.com',
      name: 'Test',
    });
  });
});
```

## pytest (Python)

```python
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import get_db, Base, engine

@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as c:
        yield c
    Base.metadata.drop_all(bind=engine)

def test_create_user(client):
    response = client.post("/api/users", json={
        "email": "test@example.com",
        "password": "password123"
    })
    assert response.status_code == 201
    assert response.json()["email"] == "test@example.com"

def test_get_user_unauthorized(client):
    response = client.get("/api/users/1")
    assert response.status_code == 401
```

## Test Categories

| Type | What to Test |
|------|--------------|
| Happy path | Normal successful operations |
| Error handling | Invalid inputs, failures |
| Authentication | Auth required, permissions |
| Edge cases | Empty data, limits, timeouts |
| Concurrency | Race conditions, deadlocks |
