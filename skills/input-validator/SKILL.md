---
name: input-validator
description: Implement input validation and sanitization. Use when the user needs to validate request data, sanitize user inputs, or create validation schemas.
---

# Input Validator

Validate and sanitize user inputs for security and data integrity.

## Validation Libraries

| Language | Library |
|----------|---------|
| JavaScript | Zod, Yup, Joi |
| Python | Pydantic, Marshmallow |
| Go | validator |

## Zod (TypeScript)

```typescript
import { z } from 'zod';

// Define schema
const userSchema = z.object({
  email: z.string().email(),
  password: z.string().min(8).max(100),
  age: z.number().int().positive().optional(),
  role: z.enum(['user', 'admin']).default('user'),
  tags: z.array(z.string()).max(10),
});

// Validate
const result = userSchema.safeParse(input);
if (!result.success) {
  console.log(result.error.format());
}

// Infer TypeScript type
type User = z.infer<typeof userSchema>;

// Transform and validate
const sanitizedSchema = z.object({
  email: z.string().email().toLowerCase().trim(),
  username: z.string()
    .min(3)
    .max(20)
    .regex(/^[a-zA-Z0-9_]+$/),
});
```

## Pydantic (Python)

```python
from pydantic import BaseModel, EmailStr, validator, Field
from typing import Optional, List

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=100)
    age: Optional[int] = Field(None, gt=0, lt=150)
    tags: List[str] = Field(default_factory=list, max_items=10)

    @validator('password')
    def password_complexity(cls, v):
        if not any(c.isupper() for c in v):
            raise ValueError('must contain uppercase')
        if not any(c.isdigit() for c in v):
            raise ValueError('must contain digit')
        return v

# Usage
try:
    user = UserCreate(**data)
except ValidationError as e:
    print(e.json())
```

## Express Middleware

```javascript
import { z } from 'zod';

const validate = (schema) => (req, res, next) => {
  const result = schema.safeParse(req.body);
  if (!result.success) {
    return res.status(400).json({
      error: 'Validation failed',
      details: result.error.format(),
    });
  }
  req.body = result.data;
  next();
};

app.post('/users', validate(userSchema), createUser);
```

## Common Validations

| Type | Validation |
|------|------------|
| Email | Format, domain |
| Password | Length, complexity |
| URL | Format, protocol |
| Phone | Format, country |
| Date | Format, range |
