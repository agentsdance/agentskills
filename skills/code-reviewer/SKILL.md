---
name: code-reviewer
description: Perform comprehensive code reviews with actionable feedback. Use when the user wants to review code changes, get feedback on pull requests, or identify code quality issues.
---

# Code Reviewer

Perform thorough code reviews with structured, actionable feedback.

## Review Process

1. **Read the code** - Understand the context and purpose
2. **Check for issues** - Identify bugs, security vulnerabilities, performance problems
3. **Suggest improvements** - Provide specific, actionable recommendations
4. **Rate severity** - Classify issues as critical, major, minor, or nitpick

## Review Categories

| Category | What to Check |
|----------|---------------|
| Correctness | Logic errors, edge cases, null handling |
| Security | Input validation, injection risks, auth issues |
| Performance | Algorithmic complexity, memory leaks, N+1 queries |
| Maintainability | Code clarity, naming, documentation |
| Style | Consistency, formatting, conventions |

## Output Format

```markdown
## Code Review Summary

**Files Reviewed:** 3
**Issues Found:** 5 (1 critical, 2 major, 2 minor)

### Critical Issues
- [file.py:42] SQL injection vulnerability in user input handling

### Major Issues
- [file.py:15] Missing null check could cause runtime exception
- [utils.js:88] Inefficient loop with O(n²) complexity

### Minor Issues
- [file.py:23] Variable name 'x' is not descriptive
- [utils.js:12] Unused import statement

### Suggestions
- Consider extracting the validation logic into a separate function
- Add unit tests for the edge cases identified
```

## Usage

When asked to review code:
1. Identify all files to review
2. Analyze each file systematically
3. Provide structured feedback with line numbers
4. Prioritize issues by severity
5. Include positive feedback for well-written code
