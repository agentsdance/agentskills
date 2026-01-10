---
name: contributing-guide-writer
description: Write CONTRIBUTING.md files for open source projects. Use when the user needs to create contribution guidelines, set up contributor expectations, or document the contribution process.
---

# Contributing Guide Writer

Create comprehensive contribution guidelines for open source projects.

## CONTRIBUTING.md Template

```markdown
# Contributing to Project Name

Thank you for your interest in contributing! This document provides
guidelines and steps for contributing.

## Code of Conduct

This project follows our [Code of Conduct](CODE_OF_CONDUCT.md).
By participating, you agree to uphold this code.

## How to Contribute

### Reporting Bugs

Before creating a bug report, please check existing issues.
When creating a report, include:

- **Description**: Clear description of the bug
- **Steps to Reproduce**: Numbered steps to reproduce
- **Expected Behavior**: What should happen
- **Actual Behavior**: What actually happens
- **Environment**: OS, browser, version numbers
- **Screenshots**: If applicable

### Suggesting Features

We welcome feature suggestions! Please include:

- **Problem**: What problem does this solve?
- **Solution**: Your proposed solution
- **Alternatives**: Other solutions you considered
- **Context**: Any additional context

### Pull Requests

1. **Fork** the repository
2. **Clone** your fork: `git clone https://github.com/you/repo.git`
3. **Branch**: `git checkout -b feature/your-feature`
4. **Install**: `npm install`
5. **Code**: Make your changes
6. **Test**: `npm test`
7. **Commit**: Follow commit message guidelines below
8. **Push**: `git push origin feature/your-feature`
9. **PR**: Open a pull request

## Development Setup

```bash
# Install dependencies
npm install

# Run tests
npm test

# Run linter
npm run lint

# Start dev server
npm run dev
```

## Commit Message Guidelines

We follow [Conventional Commits](https://conventionalcommits.org):

```
feat(scope): add new feature
fix(scope): fix bug description
docs(scope): update documentation
test(scope): add tests
refactor(scope): refactor code
```

## Code Style

- Run `npm run lint` before committing
- Write tests for new features
- Update documentation as needed
- Keep PRs focused and small

## Review Process

1. Maintainers will review within 3 business days
2. Address any requested changes
3. Once approved, a maintainer will merge

## Questions?

- Open a [Discussion](link)
- Join our [Discord](link)
- Email: maintainers@example.com
```

## Sections Checklist

| Section | Purpose |
|---------|---------|
| Code of Conduct | Set behavior expectations |
| Bug Reports | Guide issue creation |
| Feature Requests | Structure proposals |
| Pull Requests | Document PR process |
| Development Setup | Enable contribution |
| Code Style | Maintain consistency |
| Review Process | Set expectations |
