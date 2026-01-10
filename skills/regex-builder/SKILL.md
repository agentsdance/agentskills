---
name: regex-builder
description: Build and explain regular expressions. Use when the user needs to create regex patterns, understand existing patterns, or validate text matching.
---

# Regex Builder

Create, explain, and test regular expressions.

## Common Patterns

| Pattern | Matches | Example |
|---------|---------|---------|
| `\d+` | One or more digits | "123" |
| `\w+` | Word characters | "hello_123" |
| `\s+` | Whitespace | "   " |
| `[a-z]+` | Lowercase letters | "abc" |
| `.*` | Any characters | "anything" |
| `^...$` | Full string match | anchored |

## Useful Regex Examples

### Email Validation
```regex
^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$
```
- `[a-zA-Z0-9._%+-]+` - Local part (before @)
- `@` - Literal @ symbol
- `[a-zA-Z0-9.-]+` - Domain name
- `\.[a-zA-Z]{2,}` - TLD (.com, .org, etc.)

### URL Matching
```regex
https?:\/\/[\w\-.]+(:\d+)?(\/[\w\-._~:/?#\[\]@!$&'()*+,;=%]*)?
```

### Phone Number (US)
```regex
^(\+1)?[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}$
```

### Date (YYYY-MM-DD)
```regex
^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$
```

## Regex Flags

| Flag | Description |
|------|-------------|
| `g` | Global (find all matches) |
| `i` | Case insensitive |
| `m` | Multiline mode |
| `s` | Dotall (. matches newlines) |

## Testing in JavaScript

```javascript
const pattern = /\d+/g;
const text = "I have 3 apples and 5 oranges";
const matches = text.match(pattern); // ["3", "5"]

// With named groups
const datePattern = /(?<year>\d{4})-(?<month>\d{2})-(?<day>\d{2})/;
const result = "2024-01-15".match(datePattern);
console.log(result.groups.year); // "2024"
```
