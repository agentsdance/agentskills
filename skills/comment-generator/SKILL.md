---
name: comment-generator
description: Generate meaningful code comments. Use when the user needs to add comments explaining complex logic, document intent, or improve code readability.
---

# Comment Generator

Write meaningful, maintainable code comments.

## Comment Types

### File Header
```javascript
/**
 * @fileoverview User authentication service handling login, logout,
 * and session management.
 *
 * @module services/auth
 * @requires jsonwebtoken
 * @requires bcrypt
 *
 * @author Development Team
 * @since 1.0.0
 */
```

### Function Comment
```javascript
/**
 * Validate user credentials and return authentication tokens.
 *
 * This function checks the provided credentials against the database,
 * generates JWT tokens if valid, and records the login attempt.
 *
 * @param {string} email - User's email address
 * @param {string} password - Plain text password to verify
 * @returns {Promise<{accessToken: string, refreshToken: string}>}
 * @throws {AuthenticationError} If credentials are invalid
 */
async function login(email, password) {}
```

### Inline Comments (When Needed)
```javascript
function calculateDiscount(price, user) {
  // Apply loyalty discount for users with 5+ years membership
  const loyaltyYears = calculateMembershipYears(user.joinDate);
  const loyaltyDiscount = loyaltyYears >= 5 ? 0.1 : 0;

  // Stack promotions but cap at 30% max discount
  const totalDiscount = Math.min(
    loyaltyDiscount + user.promoDiscount,
    0.3  // Business rule: max 30% discount
  );

  return price * (1 - totalDiscount);
}
```

### TODO Comments
```javascript
// TODO: Implement rate limiting before production release
// TODO(john): Refactor this to use the new authentication service
// FIXME: Memory leak when processing large files - see issue #123
// HACK: Temporary workaround for API bug, remove after v2.0 release
// NOTE: This algorithm assumes sorted input
```

## When to Comment

| Situation | Comment? | Example |
|-----------|----------|---------|
| Complex algorithm | Yes | Explain the approach |
| Business rules | Yes | Document the "why" |
| Workarounds | Yes | Explain the reason |
| Self-evident code | No | `i++; // increment i` |
| Public API | Yes | Document usage |

## When NOT to Comment

```javascript
// Bad: States the obvious
// Set user name to the name parameter
user.name = name;

// Bad: Outdated comment
// Calculate tax at 5%
const tax = amount * 0.1;  // Actually 10%!

// Good: Let code speak for itself
const isEligibleForDiscount = user.purchaseCount > 10 && user.isActive;
```

## Best Practices

- Explain **why**, not **what**
- Keep comments updated with code
- Use descriptive variable names instead of comments
- Document edge cases and assumptions
- Link to external resources (specs, tickets) when relevant
