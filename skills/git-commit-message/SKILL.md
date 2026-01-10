---
name: git-commit-message
description: Generate clear, conventional commit messages following best practices. Use when the user wants help writing commit messages, needs to follow conventional commits format, or wants descriptive git history.
---

# Git Commit Message Generator

Generate well-structured commit messages following conventional commits specification.

## Conventional Commits Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

## Commit Types

| Type | Description |
|------|-------------|
| feat | New feature |
| fix | Bug fix |
| docs | Documentation changes |
| style | Formatting, missing semicolons, etc. |
| refactor | Code restructuring without behavior change |
| perf | Performance improvements |
| test | Adding or updating tests |
| build | Build system or dependencies |
| ci | CI/CD configuration |
| chore | Maintenance tasks |

## Rules

1. **Subject line**: Max 50 characters, imperative mood, no period
2. **Body**: Wrap at 72 characters, explain what and why
3. **Footer**: Reference issues, breaking changes

## Examples

```
feat(auth): add OAuth2 login with Google

Implement Google OAuth2 authentication flow with automatic
account creation for new users. Tokens are stored securely
in encrypted cookies.

Closes #123
```

```
fix(api): handle null response from payment gateway

The payment gateway occasionally returns null instead of
an error object. Added null check to prevent TypeError.

Fixes #456
```

## Usage

1. Run `git diff --staged` to see changes
2. Analyze the nature of changes
3. Determine appropriate type and scope
4. Write concise subject line
5. Add body if changes need explanation
