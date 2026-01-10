---
name: linter-fixer
description: Fix linting errors and enforce code style. Use when the user has ESLint, Prettier, or other linter errors and needs help resolving them.
---

# Linter Fixer

Resolve linting errors and maintain consistent code style.

## Common Linters

| Language | Linter | Formatter |
|----------|--------|-----------|
| JavaScript/TS | ESLint | Prettier |
| Python | flake8, pylint | Black |
| Go | golint | gofmt |
| Rust | clippy | rustfmt |
| Ruby | RuboCop | - |

## ESLint Common Fixes

### no-unused-vars
```javascript
// Error: 'x' is defined but never used
const x = 5;

// Fix: Remove or use the variable
const x = 5;
console.log(x);

// Or prefix with underscore if intentionally unused
const _x = 5;
```

### prefer-const
```javascript
// Error: 'x' is never reassigned, use 'const'
let x = 5;
return x;

// Fix:
const x = 5;
return x;
```

### no-console
```javascript
// Error: Unexpected console statement
console.log('debug');

// Fix: Use logger or remove
logger.debug('debug');
```

## Auto-fix Commands

```bash
# ESLint
npx eslint . --fix

# Prettier
npx prettier --write .

# Python Black
black .

# Go
gofmt -w .

# Rust
cargo fmt
```

## Configuration

### .eslintrc.js
```javascript
module.exports = {
  extends: ['eslint:recommended'],
  rules: {
    'no-unused-vars': 'warn',
    'no-console': 'off',
  },
};
```

### .prettierrc
```json
{
  "semi": true,
  "singleQuote": true,
  "tabWidth": 2,
  "trailingComma": "es5"
}
```
