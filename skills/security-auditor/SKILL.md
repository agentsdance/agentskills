---
name: security-auditor
description: Audit code for security vulnerabilities. Use when the user needs to check for security issues, review code for vulnerabilities, or perform security assessments.
---

# Security Auditor

Identify and fix security vulnerabilities in code.

## OWASP Top 10 Checks

### 1. Injection (SQL, NoSQL, Command)
```javascript
// Vulnerable
const query = `SELECT * FROM users WHERE id = ${userId}`;

// Safe (parameterized)
const query = 'SELECT * FROM users WHERE id = $1';
const result = await db.query(query, [userId]);
```

### 2. Broken Authentication
```javascript
// Check for:
// - Weak password policies
// - Missing rate limiting
// - Session fixation
// - Exposed credentials in URLs

// Good practices
const session = {
  secret: process.env.SESSION_SECRET,
  cookie: {
    httpOnly: true,
    secure: true,
    sameSite: 'strict',
    maxAge: 3600000,
  },
};
```

### 3. XSS (Cross-Site Scripting)
```javascript
// Vulnerable
element.innerHTML = userInput;

// Safe
element.textContent = userInput;

// React is safe by default
<div>{userInput}</div>

// Dangerous in React
<div dangerouslySetInnerHTML={{__html: userInput}} />
```

### 4. Insecure Direct Object Reference
```javascript
// Vulnerable
app.get('/api/documents/:id', (req, res) => {
  return Document.findById(req.params.id);
});

// Safe (check ownership)
app.get('/api/documents/:id', (req, res) => {
  return Document.findOne({
    _id: req.params.id,
    userId: req.user.id  // Verify ownership
  });
});
```

## Security Headers

```javascript
// Using helmet.js
app.use(helmet({
  contentSecurityPolicy: {
    directives: {
      defaultSrc: ["'self'"],
      scriptSrc: ["'self'"],
      styleSrc: ["'self'", "'unsafe-inline'"],
    },
  },
  hsts: { maxAge: 31536000, includeSubDomains: true },
}));
```

## Audit Checklist

| Category | Check |
|----------|-------|
| Input Validation | All user input sanitized |
| Authentication | Strong passwords, MFA |
| Authorization | Proper access controls |
| Data Protection | Encryption at rest/transit |
| Session Management | Secure cookies, timeouts |
| Error Handling | No sensitive info leaked |
| Dependencies | No known vulnerabilities |

## Tools

```bash
# npm audit
npm audit
npm audit fix

# Snyk
snyk test

# SAST
semgrep --config auto .
```
