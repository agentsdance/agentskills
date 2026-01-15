---
name: api-rate-limiter
description: Implement rate limiting for APIs. Use when the user needs to protect endpoints from abuse, implement throttling, or manage API quotas.
---

# API Rate Limiter

Protect APIs with rate limiting and throttling.

## Rate Limiting Strategies

| Strategy | Description | Use Case |
|----------|-------------|----------|
| Fixed Window | Count requests per time window | Simple limits |
| Sliding Window | Rolling time window | Smoother limits |
| Token Bucket | Refilling tokens over time | Burst allowance |
| Leaky Bucket | Constant output rate | Steady throughput |

## Express.js Implementation

```javascript
import rateLimit from 'express-rate-limit';

const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100, // 100 requests per window
  message: {
    error: 'Too many requests',
    retryAfter: '15 minutes'
  },
  standardHeaders: true, // Return rate limit info in headers
});

app.use('/api', limiter);
```

## Redis-based Rate Limiter

```javascript
import Redis from 'ioredis';

const redis = new Redis();

async function rateLimit(key, limit, windowSecs) {
  const current = await redis.incr(key);

  if (current === 1) {
    await redis.expire(key, windowSecs);
  }

  if (current > limit) {
    const ttl = await redis.ttl(key);
    return { allowed: false, retryAfter: ttl };
  }

  return { allowed: true, remaining: limit - current };
}

// Usage
const result = await rateLimit(`ratelimit:${userId}`, 100, 3600);
```

## Response Headers

```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1640995200
Retry-After: 3600
```

## Tiered Limits

```javascript
const tiers = {
  free: { requests: 100, window: '1h' },
  basic: { requests: 1000, window: '1h' },
  pro: { requests: 10000, window: '1h' },
  enterprise: { requests: 100000, window: '1h' },
};

function getLimiter(userTier) {
  const tier = tiers[userTier] || tiers.free;
  return rateLimit({
    windowMs: parseWindow(tier.window),
    max: tier.requests,
  });
}
```

## Best Practices

- Return informative rate limit headers
- Provide clear error messages with retry timing
- Consider separate limits for different endpoints
- Log rate limit violations for monitoring
