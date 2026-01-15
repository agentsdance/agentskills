---
name: authentication-implementer
description: Implement authentication systems with best practices. Use when the user needs to add login, JWT tokens, OAuth, or session management.
---

# Authentication Implementer

Implement secure authentication flows and patterns.

## Authentication Methods

| Method | Use Case | Security |
|--------|----------|----------|
| Session | Traditional web apps | High with HTTPS |
| JWT | APIs, microservices | Medium-High |
| OAuth2 | Third-party login | High |
| API Keys | Service-to-service | Medium |

## JWT Implementation

### Token Generation
```javascript
import jwt from 'jsonwebtoken';

function generateTokens(user) {
  const accessToken = jwt.sign(
    { userId: user.id, role: user.role },
    process.env.JWT_SECRET,
    { expiresIn: '15m' }
  );

  const refreshToken = jwt.sign(
    { userId: user.id },
    process.env.JWT_REFRESH_SECRET,
    { expiresIn: '7d' }
  );

  return { accessToken, refreshToken };
}
```

### Middleware
```javascript
function authenticate(req, res, next) {
  const token = req.headers.authorization?.replace('Bearer ', '');

  if (!token) {
    return res.status(401).json({ error: 'No token provided' });
  }

  try {
    const decoded = jwt.verify(token, process.env.JWT_SECRET);
    req.user = decoded;
    next();
  } catch (error) {
    res.status(401).json({ error: 'Invalid token' });
  }
}
```

## Password Hashing
```javascript
import bcrypt from 'bcrypt';

async function hashPassword(password) {
  return bcrypt.hash(password, 12);
}

async function verifyPassword(password, hash) {
  return bcrypt.compare(password, hash);
}
```

## OAuth2 Flow
```javascript
// 1. Redirect to provider
app.get('/auth/google', (req, res) => {
  const url = `https://accounts.google.com/o/oauth2/v2/auth?
    client_id=${CLIENT_ID}&
    redirect_uri=${REDIRECT_URI}&
    response_type=code&
    scope=email profile`;
  res.redirect(url);
});

// 2. Handle callback
app.get('/auth/callback', async (req, res) => {
  const { code } = req.query;
  const tokens = await exchangeCodeForTokens(code);
  const user = await getUserInfo(tokens.access_token);
  // Create session or JWT
});
```

## Security Checklist

- [ ] Use HTTPS only
- [ ] Hash passwords with bcrypt/argon2
- [ ] Implement rate limiting
- [ ] Use secure cookie flags
- [ ] Validate and sanitize inputs
