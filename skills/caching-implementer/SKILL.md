---
name: caching-implementer
description: Implement caching strategies for better performance. Use when the user needs to add Redis caching, memoization, or cache invalidation logic.
---

# Caching Implementer

Add caching to improve application performance.

## Caching Strategies

| Strategy | Description | Use Case |
|----------|-------------|----------|
| Cache-Aside | App manages cache reads/writes | General purpose |
| Read-Through | Cache fetches on miss | Simple reads |
| Write-Through | Write to cache and DB | Data consistency |
| Write-Behind | Async DB writes | High write volume |

## Redis Caching

```javascript
import Redis from 'ioredis';
const redis = new Redis();

// Cache-aside pattern
async function getUser(userId) {
  const cacheKey = `user:${userId}`;

  // Try cache first
  const cached = await redis.get(cacheKey);
  if (cached) {
    return JSON.parse(cached);
  }

  // Fetch from database
  const user = await db.users.findById(userId);

  // Store in cache
  await redis.setex(cacheKey, 3600, JSON.stringify(user));

  return user;
}

// Invalidate on update
async function updateUser(userId, data) {
  await db.users.update(userId, data);
  await redis.del(`user:${userId}`);
}
```

## Cache Decorator Pattern

```python
from functools import wraps
import json
import redis

r = redis.Redis()

def cached(ttl=3600):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            key = f"{func.__name__}:{hash(str(args) + str(kwargs))}"
            cached = r.get(key)
            if cached:
                return json.loads(cached)
            result = func(*args, **kwargs)
            r.setex(key, ttl, json.dumps(result))
            return result
        return wrapper
    return decorator

@cached(ttl=300)
def get_expensive_data(param):
    # Expensive computation
    return result
```

## HTTP Caching Headers

```javascript
app.get('/api/data', (req, res) => {
  res.set({
    'Cache-Control': 'public, max-age=300',
    'ETag': calculateETag(data),
    'Last-Modified': lastModified.toUTCString(),
  });
  res.json(data);
});
```

## Cache Invalidation Patterns

```javascript
// Tag-based invalidation
await redis.sadd('cache:tags:user:123', 'user:123', 'user:123:orders');
await redis.del(await redis.smembers('cache:tags:user:123'));

// Pattern-based invalidation
const keys = await redis.keys('user:123:*');
await redis.del(...keys);
```
