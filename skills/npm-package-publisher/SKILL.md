---
name: npm-package-publisher
description: Create and publish npm packages. Use when the user needs to build an npm library, publish packages, or manage package versioning.
---

# NPM Package Publisher

Create, build, and publish npm packages.

## Package Structure

```
my-package/
├── src/
│   ├── index.ts       # Main entry
│   └── utils.ts
├── dist/              # Built files
├── package.json
├── tsconfig.json
├── README.md
├── LICENSE
└── .npmignore
```

## package.json

```json
{
  "name": "@myorg/my-package",
  "version": "1.0.0",
  "description": "A helpful utility library",
  "main": "dist/index.js",
  "module": "dist/index.mjs",
  "types": "dist/index.d.ts",
  "exports": {
    ".": {
      "import": "./dist/index.mjs",
      "require": "./dist/index.js",
      "types": "./dist/index.d.ts"
    }
  },
  "files": [
    "dist"
  ],
  "scripts": {
    "build": "tsup src/index.ts --format cjs,esm --dts",
    "prepublishOnly": "npm run build",
    "test": "vitest"
  },
  "keywords": ["utility", "helper"],
  "author": "Your Name <you@example.com>",
  "license": "MIT",
  "repository": {
    "type": "git",
    "url": "https://github.com/myorg/my-package.git"
  },
  "bugs": {
    "url": "https://github.com/myorg/my-package/issues"
  },
  "homepage": "https://github.com/myorg/my-package#readme",
  "peerDependencies": {
    "react": ">=18.0.0"
  },
  "devDependencies": {
    "tsup": "^8.0.0",
    "typescript": "^5.0.0",
    "vitest": "^1.0.0"
  }
}
```

## Source Code (src/index.ts)

```typescript
/**
 * Add two numbers together.
 * @param a - First number
 * @param b - Second number
 * @returns Sum of a and b
 */
export function add(a: number, b: number): number {
  return a + b;
}

export * from './utils';

// Default export
export default { add };
```

## tsconfig.json

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ESNext",
    "moduleResolution": "node",
    "declaration": true,
    "outDir": "dist",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true
  },
  "include": ["src"],
  "exclude": ["node_modules", "dist"]
}
```

## .npmignore

```
src/
*.ts
!dist/**/*.d.ts
tsconfig.json
.github/
tests/
```

## Publishing Commands

```bash
# Login to npm
npm login

# Check what will be published
npm pack --dry-run

# Publish (public scoped package)
npm publish --access public

# Version bump
npm version patch  # 1.0.0 → 1.0.1
npm version minor  # 1.0.0 → 1.1.0
npm version major  # 1.0.0 → 2.0.0

# Publish with tag
npm publish --tag beta
```

## GitHub Actions Publish

```yaml
name: Publish
on:
  release:
    types: [published]

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
          registry-url: 'https://registry.npmjs.org'
      - run: npm ci
      - run: npm publish --access public
        env:
          NODE_AUTH_TOKEN: ${{ secrets.NPM_TOKEN }}
```
