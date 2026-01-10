---
name: code-explainer
description: Explain code in plain language with clear breakdowns. Use when the user wants to understand how code works, learn programming concepts, or onboard to a new codebase.
---

# Code Explainer

Break down code into understandable explanations.

## Explanation Levels

| Level | Audience | Detail |
|-------|----------|--------|
| Beginner | New to programming | Every concept explained |
| Intermediate | Knows basics | Focus on logic and patterns |
| Advanced | Experienced | Architecture and nuances |

## Explanation Structure

1. **Overview** - What does this code do at a high level?
2. **Step-by-step** - Walk through the logic line by line
3. **Key concepts** - Explain any patterns or techniques used
4. **Potential issues** - Note any gotchas or edge cases

## Example Explanation

Given this code:
```javascript
const debounce = (fn, delay) => {
  let timeoutId;
  return (...args) => {
    clearTimeout(timeoutId);
    timeoutId = setTimeout(() => fn(...args), delay);
  };
};
```

**Explanation:**

This creates a **debounce function** - a technique to limit how often a function runs.

**Step by step:**
1. `let timeoutId` - Creates a variable to track pending timeouts
2. `return (...args)` - Returns a new function that captures any arguments
3. `clearTimeout(timeoutId)` - Cancels any previously scheduled call
4. `setTimeout(() => fn(...args), delay)` - Schedules the function to run after the delay

**How it works:**
- Each time the returned function is called, it resets the timer
- The original function only runs when calls stop for `delay` milliseconds
- Useful for: search inputs, window resize handlers, scroll events

**Example usage:**
```javascript
const search = debounce((query) => fetchResults(query), 300);
// Only searches after user stops typing for 300ms
```
