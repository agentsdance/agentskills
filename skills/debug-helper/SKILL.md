---
name: debug-helper
description: Help debug code issues with systematic analysis. Use when the user has bugs, errors, or unexpected behavior and needs help finding the root cause.
---

# Debug Helper

Systematic approach to finding and fixing bugs.

## Debugging Process

1. **Reproduce** - Confirm the issue and understand expected vs actual behavior
2. **Isolate** - Narrow down where the bug occurs
3. **Inspect** - Examine state, data flow, and logic
4. **Hypothesize** - Form theories about the cause
5. **Test** - Verify or disprove theories
6. **Fix** - Implement the solution
7. **Verify** - Confirm the fix works and doesn't break other things

## Common Bug Patterns

| Pattern | Symptoms | Solution |
|---------|----------|----------|
| Off-by-one | Wrong count, missing items | Check loop bounds |
| Null reference | TypeError, crashes | Add null checks |
| Race condition | Intermittent failures | Add synchronization |
| State mutation | Unexpected changes | Use immutable patterns |
| Scope issues | Wrong variable values | Check closures |

## Debugging Techniques

### Add Strategic Logging
```javascript
console.log('[DEBUG] Function called with:', { userId, options });
console.log('[DEBUG] API response:', JSON.stringify(data, null, 2));
console.log('[DEBUG] State before update:', state);
```

### Use Debugger Statements
```javascript
function processOrder(order) {
  debugger; // Execution pauses here
  const total = calculateTotal(order);
  return total;
}
```

### Binary Search Debugging
1. Add a log in the middle of the suspected code
2. Determine if bug is before or after
3. Repeat until isolated

## Questions to Ask

- What changed recently?
- Does it fail consistently or intermittently?
- What are the exact inputs when it fails?
- What's different between working and failing cases?
- Are there any error messages or stack traces?
