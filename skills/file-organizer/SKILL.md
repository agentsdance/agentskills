---
name: file-organizer
description: Organize and manage files in projects. Use when the user needs to restructure project files, clean up directories, or implement file naming conventions.
---

# File Organizer

Organize and manage project file structures.

## Common Project Structures

### React/Next.js Project
```
src/
├── app/                 # Next.js App Router pages
│   ├── layout.tsx
│   ├── page.tsx
│   └── (routes)/
├── components/
│   ├── ui/              # Reusable UI components
│   │   ├── Button.tsx
│   │   ├── Input.tsx
│   │   └── index.ts
│   ├── layout/          # Layout components
│   │   ├── Header.tsx
│   │   └── Footer.tsx
│   └── features/        # Feature-specific components
│       └── auth/
├── hooks/               # Custom React hooks
├── lib/                 # Utility libraries
├── services/            # API services
├── types/               # TypeScript types
├── styles/              # Global styles
└── utils/               # Helper functions
```

### Node.js API Project
```
src/
├── controllers/         # Route handlers
├── services/            # Business logic
├── models/              # Database models
├── middleware/          # Express middleware
├── routes/              # Route definitions
├── utils/               # Helper functions
├── config/              # Configuration
├── types/               # TypeScript types
└── index.ts             # Entry point
```

## File Naming Conventions

| Convention | Example | Use Case |
|------------|---------|----------|
| kebab-case | `user-profile.ts` | Files, URLs |
| PascalCase | `UserProfile.tsx` | React components |
| camelCase | `userProfile.ts` | Modules, functions |
| SCREAMING_SNAKE | `API_KEYS.ts` | Constants |

## Barrel Exports

```typescript
// components/ui/index.ts
export { Button } from './Button';
export { Input } from './Input';
export { Card } from './Card';

// Usage
import { Button, Input, Card } from '@/components/ui';
```

## Organization Scripts

```bash
#!/bin/bash
# organize-imports.sh

# Find and move test files
find src -name "*.test.ts" -exec mv {} tests/ \;

# Create missing index files
for dir in src/components/*/; do
  if [ ! -f "${dir}index.ts" ]; then
    echo "export * from './${dir##*/}';" > "${dir}index.ts"
  fi
done
```

## VS Code Settings

```json
// .vscode/settings.json
{
  "explorer.fileNesting.enabled": true,
  "explorer.fileNesting.patterns": {
    "*.ts": "${capture}.test.ts, ${capture}.spec.ts",
    "*.tsx": "${capture}.test.tsx, ${capture}.stories.tsx",
    "package.json": "package-lock.json, yarn.lock, .npmrc"
  }
}
```

## Import Organization

```typescript
// Order: external → internal → relative → types
import React from 'react';               // 1. React
import { useQuery } from '@tanstack/react-query'; // 2. External libs

import { Button } from '@/components/ui'; // 3. Internal aliases
import { useAuth } from '@/hooks';

import { UserAvatar } from './UserAvatar'; // 4. Relative imports
import { formatDate } from '../utils';

import type { User } from '@/types';      // 5. Type imports
```
