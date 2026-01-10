---
name: changelog-generator
description: Generate changelogs from git history or manual entries. Use when the user needs to document version changes, create release notes, or track project history.
---

# Changelog Generator

Create and maintain project changelogs following Keep a Changelog format.

## Changelog Format

```markdown
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- New feature for user authentication
- API endpoint for bulk operations

### Changed
- Updated dashboard UI design
- Improved error messages

### Deprecated
- Old authentication method (use OAuth2 instead)

### Removed
- Legacy API v1 endpoints

### Fixed
- Memory leak in connection pool
- Race condition in cache invalidation

### Security
- Patched XSS vulnerability in comments

## [1.2.0] - 2024-01-15

### Added
- Dark mode support
- Export to PDF functionality

### Fixed
- Login redirect issue on mobile

## [1.1.0] - 2024-01-01

### Added
- Initial release

[Unreleased]: https://github.com/user/repo/compare/v1.2.0...HEAD
[1.2.0]: https://github.com/user/repo/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/user/repo/releases/tag/v1.1.0
```

## Generate from Git

```bash
# Using conventional-changelog
npx conventional-changelog -p angular -i CHANGELOG.md -s

# Using git log
git log --oneline --no-merges v1.0.0..HEAD

# Group by type
git log --pretty=format:"- %s" --grep="^feat" v1.0.0..HEAD
git log --pretty=format:"- %s" --grep="^fix" v1.0.0..HEAD
```

## Conventional Commits to Changelog

```javascript
const commits = [
  { type: 'feat', message: 'Add dark mode' },
  { type: 'fix', message: 'Fix login bug' },
  { type: 'docs', message: 'Update README' },
];

const typeMap = {
  feat: 'Added',
  fix: 'Fixed',
  docs: 'Documentation',
  perf: 'Performance',
  refactor: 'Changed',
};

const grouped = commits.reduce((acc, { type, message }) => {
  const section = typeMap[type] || 'Other';
  acc[section] = acc[section] || [];
  acc[section].push(message);
  return acc;
}, {});
```

## Categories

| Category | Description |
|----------|-------------|
| Added | New features |
| Changed | Changes in existing functionality |
| Deprecated | Soon-to-be removed features |
| Removed | Removed features |
| Fixed | Bug fixes |
| Security | Vulnerability fixes |
