---
name: logging-setup
description: Configure application logging infrastructure. Use when the user needs to set up logging, add log levels, or integrate with log management services.
---

# Logging Setup

Implement structured logging for applications.

## Log Levels

| Level | Use Case |
|-------|----------|
| ERROR | Failures requiring attention |
| WARN | Potential issues, degraded service |
| INFO | Important business events |
| DEBUG | Development troubleshooting |
| TRACE | Detailed execution flow |

## Winston (Node.js)

```javascript
import winston from 'winston';

const logger = winston.createLogger({
  level: process.env.LOG_LEVEL || 'info',
  format: winston.format.combine(
    winston.format.timestamp(),
    winston.format.errors({ stack: true }),
    winston.format.json()
  ),
  defaultMeta: { service: 'api' },
  transports: [
    new winston.transports.File({ filename: 'error.log', level: 'error' }),
    new winston.transports.File({ filename: 'combined.log' }),
  ],
});

if (process.env.NODE_ENV !== 'production') {
  logger.add(new winston.transports.Console({
    format: winston.format.combine(
      winston.format.colorize(),
      winston.format.simple()
    ),
  }));
}

// Usage
logger.info('User created', { userId: 123, email: 'user@example.com' });
logger.error('Database connection failed', { error: err.message });
```

## Python (structlog)

```python
import structlog

structlog.configure(
    processors=[
        structlog.stdlib.add_log_level,
        structlog.stdlib.add_logger_name,
        structlog.processors.TimeStamper(fmt="iso"),
        structlog.processors.JSONRenderer()
    ],
    wrapper_class=structlog.stdlib.BoundLogger,
    logger_factory=structlog.stdlib.LoggerFactory(),
)

logger = structlog.get_logger()

# Usage
logger.info("user_created", user_id=123, email="user@example.com")
logger.error("database_error", error=str(e), query="SELECT...")
```

## Request Logging Middleware

```javascript
const requestLogger = (req, res, next) => {
  const start = Date.now();

  res.on('finish', () => {
    logger.info('request', {
      method: req.method,
      path: req.path,
      status: res.statusCode,
      duration: Date.now() - start,
      requestId: req.id,
    });
  });

  next();
};
```

## Log Output Format

```json
{
  "timestamp": "2024-01-15T10:30:00.000Z",
  "level": "info",
  "message": "User created",
  "service": "api",
  "userId": 123,
  "requestId": "abc-123"
}
```
