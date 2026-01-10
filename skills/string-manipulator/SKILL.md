---
name: string-manipulator
description: Manipulate and transform strings. Use when the user needs string formatting, text transformations, or text processing utilities.
---

# String Manipulator

Transform and manipulate strings in various ways.

## Case Conversions

```javascript
// camelCase
function toCamelCase(str) {
  return str
    .toLowerCase()
    .replace(/[^a-zA-Z0-9]+(.)/g, (_, chr) => chr.toUpperCase());
}
// "hello world" → "helloWorld"

// PascalCase
function toPascalCase(str) {
  return str
    .toLowerCase()
    .replace(/(^|[^a-zA-Z0-9]+)(.)/g, (_, __, chr) => chr.toUpperCase());
}
// "hello world" → "HelloWorld"

// kebab-case
function toKebabCase(str) {
  return str
    .replace(/([a-z])([A-Z])/g, '$1-$2')
    .replace(/[\s_]+/g, '-')
    .toLowerCase();
}
// "helloWorld" → "hello-world"

// snake_case
function toSnakeCase(str) {
  return str
    .replace(/([a-z])([A-Z])/g, '$1_$2')
    .replace(/[\s-]+/g, '_')
    .toLowerCase();
}
// "helloWorld" → "hello_world"

// Title Case
function toTitleCase(str) {
  return str.replace(/\b\w/g, (char) => char.toUpperCase());
}
// "hello world" → "Hello World"
```

## String Utilities

```javascript
// Truncate with ellipsis
function truncate(str, maxLength) {
  if (str.length <= maxLength) return str;
  return str.slice(0, maxLength - 3) + '...';
}

// Slugify
function slugify(str) {
  return str
    .toLowerCase()
    .trim()
    .replace(/[^\w\s-]/g, '')
    .replace(/[\s_-]+/g, '-')
    .replace(/^-+|-+$/g, '');
}
// "Hello World! 123" → "hello-world-123"

// Capitalize first letter
function capitalize(str) {
  return str.charAt(0).toUpperCase() + str.slice(1);
}

// Remove extra whitespace
function cleanWhitespace(str) {
  return str.replace(/\s+/g, ' ').trim();
}

// Pad string
function padStart(str, length, char = ' ') {
  return str.padStart(length, char);
}
// padStart("5", 3, "0") → "005"
```

## Template Literals

```javascript
// Simple interpolation
function interpolate(template, data) {
  return template.replace(/\{\{(\w+)\}\}/g, (_, key) => data[key] ?? '');
}
// interpolate("Hello {{name}}!", { name: "World" }) → "Hello World!"

// Tagged template for SQL
function sql(strings, ...values) {
  return {
    text: strings.join('$'),
    values: values,
  };
}
// sql`SELECT * FROM users WHERE id = ${userId}`
```

## Regular Expression Helpers

```javascript
// Escape regex special characters
function escapeRegex(str) {
  return str.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

// Extract all matches
function extractAll(str, regex) {
  const matches = [];
  let match;
  while ((match = regex.exec(str)) !== null) {
    matches.push(match[1] || match[0]);
  }
  return matches;
}

// Replace with callback
"abc123def456".replace(/\d+/g, (match) => parseInt(match) * 2);
// "abc246def912"
```

## Common Validations

```javascript
const validators = {
  email: (str) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(str),
  url: (str) => /^https?:\/\/.+/.test(str),
  alphanumeric: (str) => /^[a-zA-Z0-9]+$/.test(str),
  numeric: (str) => /^\d+$/.test(str),
  uuid: (str) => /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(str),
};
```
