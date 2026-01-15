---
name: error-handler
description: Implement robust error handling patterns. Use when the user needs to add error handling, improve exception management, or create error recovery strategies.
---

# Error Handler

Implement comprehensive error handling strategies across languages.

## Error Handling Patterns

### Try-Catch-Finally
```javascript
async function fetchUser(id) {
  try {
    const response = await api.get(`/users/${id}`);
    return response.data;
  } catch (error) {
    if (error.response?.status === 404) {
      throw new UserNotFoundError(id);
    }
    throw new ApiError('Failed to fetch user', error);
  } finally {
    metrics.recordApiCall('fetchUser');
  }
}
```

### Result Types (Rust/Go style)
```typescript
type Result<T, E> = { ok: true; value: T } | { ok: false; error: E };

function parseJson<T>(json: string): Result<T, Error> {
  try {
    return { ok: true, value: JSON.parse(json) };
  } catch (e) {
    return { ok: false, error: e as Error };
  }
}
```

### Error Boundaries (React)
```jsx
class ErrorBoundary extends React.Component {
  state = { hasError: false };

  static getDerivedStateFromError(error) {
    return { hasError: true };
  }

  render() {
    if (this.state.hasError) {
      return <FallbackUI />;
    }
    return this.props.children;
  }
}
```

## Best Practices

| Practice | Description |
|----------|-------------|
| Be specific | Catch specific exceptions, not generic |
| Fail fast | Validate inputs early |
| Log context | Include relevant state in error messages |
| Graceful degradation | Provide fallback behavior |
| Don't swallow | Always handle or rethrow |

## Custom Error Classes

```python
class AppError(Exception):
    def __init__(self, message, code=None, details=None):
        super().__init__(message)
        self.code = code
        self.details = details or {}

class ValidationError(AppError):
    def __init__(self, field, message):
        super().__init__(f"Validation failed for {field}: {message}")
        self.field = field
```
