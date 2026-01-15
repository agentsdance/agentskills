---
name: type-generator
description: Generate TypeScript types and interfaces from various sources. Use when the user needs to create types from JSON, API responses, database schemas, or other data structures.
---

# Type Generator

Generate TypeScript types and interfaces from data sources.

## From JSON

Input:
```json
{
  "id": 123,
  "name": "John Doe",
  "email": "john@example.com",
  "roles": ["admin", "user"],
  "profile": {
    "avatar": "https://...",
    "bio": null
  }
}
```

Output:
```typescript
interface User {
  id: number;
  name: string;
  email: string;
  roles: string[];
  profile: {
    avatar: string;
    bio: string | null;
  };
}
```

## From API Response

```typescript
// Generate from OpenAPI/Swagger spec
interface ApiResponse<T> {
  data: T;
  meta: {
    page: number;
    total: number;
    hasMore: boolean;
  };
}

interface PaginatedUsers extends ApiResponse<User[]> {}
```

## From Database Schema

```sql
CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(255) NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);
```

Generates:
```typescript
interface User {
  id: number;
  email: string;
  createdAt: Date;
}
```

## Type Utilities

```typescript
// Make all properties optional
type Partial<T> = { [P in keyof T]?: T[P] };

// Make all properties required
type Required<T> = { [P in keyof T]-?: T[P] };

// Pick specific properties
type Pick<T, K extends keyof T> = { [P in K]: T[P] };

// Omit specific properties
type Omit<T, K extends keyof T> = Pick<T, Exclude<keyof T, K>>;
```

## Usage

1. Provide sample data or schema
2. Specify naming conventions (camelCase, PascalCase)
3. Choose optionality handling
4. Generate with or without JSDoc comments
