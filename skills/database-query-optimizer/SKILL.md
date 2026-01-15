---
name: database-query-optimizer
description: Optimize database queries for better performance. Use when the user needs to improve slow queries, add indexes, or optimize database operations.
---

# Database Query Optimizer

Improve database query performance across SQL and NoSQL databases.

## Query Analysis

### Explain Plans (PostgreSQL)
```sql
EXPLAIN ANALYZE SELECT * FROM users WHERE email = 'test@example.com';

-- Output interpretation
Seq Scan on users  (cost=0.00..35.50 rows=1 width=100)
  Filter: (email = 'test@example.com'::text)
  Rows Removed by Filter: 999
```

### Add Index
```sql
CREATE INDEX idx_users_email ON users(email);

-- After index
Index Scan using idx_users_email on users  (cost=0.00..8.27 rows=1 width=100)
```

## Common Optimizations

### Avoid SELECT *
```sql
-- Bad
SELECT * FROM users WHERE id = 1;

-- Good
SELECT id, name, email FROM users WHERE id = 1;
```

### Use JOINs Instead of Subqueries
```sql
-- Bad
SELECT * FROM orders WHERE user_id IN (SELECT id FROM users WHERE status = 'active');

-- Good
SELECT o.* FROM orders o
JOIN users u ON o.user_id = u.id
WHERE u.status = 'active';
```

### Batch Inserts
```sql
-- Bad: Individual inserts
INSERT INTO items (name) VALUES ('a');
INSERT INTO items (name) VALUES ('b');

-- Good: Batch insert
INSERT INTO items (name) VALUES ('a'), ('b'), ('c');
```

## Index Types

| Type | Use Case |
|------|----------|
| B-tree | Default, equality and range |
| Hash | Equality only |
| GIN | Full-text, arrays, JSONB |
| GiST | Geometric, full-text |
| Partial | Subset of rows |

## MongoDB Optimization

```javascript
// Check query explanation
db.users.find({ email: "test@example.com" }).explain("executionStats");

// Create index
db.users.createIndex({ email: 1 });

// Compound index
db.orders.createIndex({ userId: 1, createdAt: -1 });
```
