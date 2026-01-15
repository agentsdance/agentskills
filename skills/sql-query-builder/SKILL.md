---
name: sql-query-builder
description: Build complex SQL queries with best practices. Use when the user needs to write SELECT, INSERT, UPDATE queries, or optimize SQL statements.
---

# SQL Query Builder

Construct efficient, readable SQL queries.

## SELECT Queries

### Basic with Filtering
```sql
SELECT
    u.id,
    u.name,
    u.email,
    COUNT(o.id) AS order_count
FROM users u
LEFT JOIN orders o ON u.id = o.user_id
WHERE u.created_at >= '2024-01-01'
  AND u.status = 'active'
GROUP BY u.id, u.name, u.email
HAVING COUNT(o.id) > 5
ORDER BY order_count DESC
LIMIT 100;
```

### Window Functions
```sql
SELECT
    product_id,
    sale_date,
    amount,
    SUM(amount) OVER (
        PARTITION BY product_id
        ORDER BY sale_date
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_total,
    ROW_NUMBER() OVER (
        PARTITION BY product_id
        ORDER BY amount DESC
    ) AS rank
FROM sales;
```

### Common Table Expressions (CTE)
```sql
WITH monthly_sales AS (
    SELECT
        DATE_TRUNC('month', sale_date) AS month,
        SUM(amount) AS total
    FROM sales
    GROUP BY DATE_TRUNC('month', sale_date)
),
growth AS (
    SELECT
        month,
        total,
        LAG(total) OVER (ORDER BY month) AS prev_month,
        (total - LAG(total) OVER (ORDER BY month)) / LAG(total) OVER (ORDER BY month) * 100 AS growth_pct
    FROM monthly_sales
)
SELECT * FROM growth WHERE growth_pct > 10;
```

## INSERT/UPDATE/DELETE

```sql
-- Insert with returning
INSERT INTO users (name, email)
VALUES ('John', 'john@example.com')
RETURNING id, created_at;

-- Upsert (PostgreSQL)
INSERT INTO metrics (key, value)
VALUES ('page_views', 1)
ON CONFLICT (key)
DO UPDATE SET value = metrics.value + EXCLUDED.value;

-- Update with join
UPDATE orders o
SET status = 'shipped'
FROM shipments s
WHERE s.order_id = o.id
  AND s.shipped_at IS NOT NULL;

-- Delete with subquery
DELETE FROM logs
WHERE created_at < NOW() - INTERVAL '30 days';
```

## Best Practices

| Practice | Description |
|----------|-------------|
| Use aliases | Improve readability |
| Avoid SELECT * | Specify columns |
| Index filters | Add indexes for WHERE clauses |
| EXPLAIN | Analyze query plans |
