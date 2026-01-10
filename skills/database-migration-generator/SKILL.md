---
name: database-migration-generator
description: Generate database migration files. Use when the user needs to create schema changes, add tables, modify columns, or manage database versions.
---

# Database Migration Generator

Create and manage database schema migrations.

## Migration Frameworks

| Framework | Language | Command |
|-----------|----------|---------|
| Prisma | TypeScript | `npx prisma migrate dev` |
| Knex | JavaScript | `npx knex migrate:make` |
| Alembic | Python | `alembic revision` |
| Goose | Go | `goose create` |
| Rails | Ruby | `rails generate migration` |

## Prisma Migration

```prisma
// schema.prisma
model User {
  id        Int      @id @default(autoincrement())
  email     String   @unique
  name      String?
  posts     Post[]
  createdAt DateTime @default(now())
  updatedAt DateTime @updatedAt
}

model Post {
  id        Int      @id @default(autoincrement())
  title     String
  content   String?
  published Boolean  @default(false)
  authorId  Int
  author    User     @relation(fields: [authorId], references: [id])
}
```

## Raw SQL Migration

```sql
-- migrations/001_create_users.up.sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    name VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_users_email ON users(email);

-- migrations/001_create_users.down.sql
DROP TABLE IF EXISTS users;
```

## Knex Migration

```javascript
// migrations/20240115_create_users.js
exports.up = function(knex) {
  return knex.schema.createTable('users', (table) => {
    table.increments('id').primary();
    table.string('email').unique().notNullable();
    table.string('name');
    table.timestamps(true, true);
  });
};

exports.down = function(knex) {
  return knex.schema.dropTable('users');
};
```

## Common Operations

```sql
-- Add column
ALTER TABLE users ADD COLUMN phone VARCHAR(20);

-- Rename column
ALTER TABLE users RENAME COLUMN name TO full_name;

-- Change column type
ALTER TABLE users ALTER COLUMN phone TYPE VARCHAR(50);

-- Add index
CREATE INDEX idx_users_name ON users(full_name);

-- Add foreign key
ALTER TABLE posts ADD CONSTRAINT fk_author
  FOREIGN KEY (author_id) REFERENCES users(id);
```

## Best Practices

- Always create both up and down migrations
- Test migrations on a copy of production data
- Keep migrations small and focused
- Never modify a migration after it's been applied
