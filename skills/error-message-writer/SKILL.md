---
name: error-message-writer
description: Write clear, helpful error messages. Use when the user needs to improve error handling UX, create user-friendly messages, or standardize error formats.
---

# Error Message Writer

Create clear, actionable error messages for better UX.

## Error Message Structure

```
[What went wrong] + [Why it happened] + [How to fix it]
```

## Good vs Bad Examples

| Bad | Good |
|-----|------|
| "Error" | "Unable to save your changes. The file may be open in another program." |
| "Invalid input" | "Email address is invalid. Please enter a valid email like name@example.com" |
| "Error 500" | "Something went wrong on our end. Please try again in a few minutes." |
| "Forbidden" | "You don't have permission to view this page. Contact your admin for access." |
| "Network error" | "Unable to connect. Please check your internet connection and try again." |

## Error Message Templates

### Validation Errors
```javascript
const validationMessages = {
  required: (field) => `${field} is required`,
  email: 'Please enter a valid email address',
  minLength: (field, min) => `${field} must be at least ${min} characters`,
  maxLength: (field, max) => `${field} cannot exceed ${max} characters`,
  pattern: (field) => `${field} format is invalid`,
  unique: (field) => `This ${field} is already taken`,
};
```

### API Errors
```javascript
const apiErrors = {
  401: 'Your session has expired. Please log in again.',
  403: "You don't have permission to perform this action.",
  404: "The requested resource couldn't be found.",
  429: 'Too many requests. Please wait a moment and try again.',
  500: 'Something went wrong. Our team has been notified.',
  503: "We're temporarily unavailable. Please try again shortly.",
};
```

### Form Errors
```javascript
function formatFormErrors(errors) {
  return {
    email: {
      required: 'Email is required',
      invalid: 'Please enter a valid email address',
      taken: 'This email is already registered. Try logging in instead.',
    },
    password: {
      required: 'Password is required',
      weak: 'Password must include uppercase, lowercase, and a number',
      mismatch: 'Passwords do not match',
    },
  };
}
```

## Guidelines

| Guideline | Example |
|-----------|---------|
| Be specific | "File too large (max 5MB)" not "Upload failed" |
| Be human | "Oops!" not "EXCEPTION_OCCURRED" |
| Suggest action | "Try refreshing the page" |
| Avoid blame | "We couldn't process..." not "You entered wrong..." |
| Avoid jargon | "Connection lost" not "ECONNRESET" |

## Error Component (React)

```jsx
function ErrorMessage({ type, field, context }) {
  const messages = {
    network: 'Unable to connect. Check your internet and try again.',
    permission: `You need ${context?.requiredRole} access for this.`,
    notFound: `We couldn't find that ${field || 'item'}.`,
    validation: `Please check your ${field} and try again.`,
  };

  return (
    <div role="alert" className="error">
      <span className="error-icon">!</span>
      <span>{messages[type]}</span>
    </div>
  );
}
```
