---
name: env-setup
description: Set up development environment configurations. Use when the user needs to create .env files, manage environment variables, or configure development settings.
---

# Environment Setup

Configure development environment variables and settings.

## .env File Structure

```bash
# Application
APP_NAME=MyApp
APP_ENV=development
APP_DEBUG=true
APP_URL=http://localhost:3000

# Database
DB_HOST=localhost
DB_PORT=5432
DB_NAME=myapp_dev
DB_USER=postgres
DB_PASSWORD=secret

# External Services
REDIS_URL=redis://localhost:6379
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
AWS_REGION=us-east-1

# API Keys
STRIPE_SECRET_KEY=sk_test_...
SENDGRID_API_KEY=SG...
```

## Best Practices

| Practice | Description |
|----------|-------------|
| Never commit secrets | Add .env to .gitignore |
| Use .env.example | Template with placeholder values |
| Validate on startup | Fail fast if required vars missing |
| Use strong typing | Parse and validate values |

## .env.example Template

```bash
# Copy this file to .env and fill in the values
APP_NAME=MyApp
APP_ENV=development
APP_DEBUG=false

# Database (required)
DB_HOST=
DB_PORT=5432
DB_NAME=
DB_USER=
DB_PASSWORD=

# Optional services
REDIS_URL=
```

## Loading Environment Variables

### Node.js (dotenv)
```javascript
import 'dotenv/config';
const dbHost = process.env.DB_HOST;
```

### Python (python-dotenv)
```python
from dotenv import load_dotenv
load_dotenv()
db_host = os.getenv('DB_HOST')
```

### Validation (zod)
```typescript
import { z } from 'zod';

const envSchema = z.object({
  DB_HOST: z.string(),
  DB_PORT: z.coerce.number().default(5432),
  APP_DEBUG: z.coerce.boolean().default(false),
});

export const env = envSchema.parse(process.env);
```
