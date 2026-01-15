---
name: release-notes-writer
description: Write release notes for software versions. Use when the user needs to communicate changes to users, create version announcements, or document releases.
---

# Release Notes Writer

Create clear, user-focused release notes.

## Release Notes Template

```markdown
# Release Notes - v2.1.0

**Release Date:** January 15, 2024

We're excited to announce version 2.1.0 with dark mode support,
performance improvements, and important bug fixes.

## Highlights

### Dark Mode
You asked, we delivered! Toggle dark mode in Settings > Appearance.
Your preference syncs across all your devices.

### 50% Faster Loading
We've optimized our caching system. Most pages now load
in under 1 second.

## New Features

- **Dark Mode**: Full dark theme support across the application
- **Bulk Export**: Export multiple items at once from the dashboard
- **Keyboard Shortcuts**: Press `?` to see all available shortcuts

## Improvements

- Dashboard loads 50% faster
- Search results are now more relevant
- Better mobile responsiveness on tablets
- Reduced memory usage by 30%

## Bug Fixes

- Fixed: Images not loading in Safari
- Fixed: Export failing for files over 10MB
- Fixed: Notification badge not clearing after reading
- Fixed: Timezone issues in scheduled reports

## Breaking Changes

- **API v1 Deprecated**: API v1 will be removed on March 1, 2024.
  Please migrate to API v2. See [migration guide](link).

## Known Issues

- Dark mode may flicker briefly on initial load (fix coming in 2.1.1)

## Upgrade Instructions

No action required. The update will be applied automatically.

---

Questions? Contact support@example.com
```

## Writing Guidelines

| Guideline | Description |
|-----------|-------------|
| Lead with benefits | Start with what users gain |
| Use plain language | Avoid technical jargon |
| Be specific | "50% faster" not "improved performance" |
| Group logically | Features, fixes, breaking changes |
| Include migration steps | If action is required |

## Audience-Specific Notes

### For End Users
```markdown
## What's New

You can now use dark mode! Enable it in Settings.
This reduces eye strain when working at night.
```

### For Developers
```markdown
## API Changes

- Added `GET /api/v2/users/bulk` endpoint
- Deprecated: `includeDeleted` parameter (use `status=all` instead)
- New rate limit: 1000 requests/minute (up from 500)
```

## Version Naming

| Type | Version | Example Changes |
|------|---------|-----------------|
| Major (X.0.0) | Breaking changes | API v1 → v2 |
| Minor (1.X.0) | New features | Dark mode added |
| Patch (1.0.X) | Bug fixes | Fixed login issue |
