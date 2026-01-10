---
name: gitignore-generator
description: Generate appropriate .gitignore files for projects. Use when the user needs to create or update gitignore rules for different languages, frameworks, or tools.
---

# Gitignore Generator

Create comprehensive .gitignore files for any project type.

## Common Patterns by Language

### Node.js
```gitignore
node_modules/
npm-debug.log*
yarn-error.log
.pnpm-store/
dist/
build/
.env
.env.local
.env.*.local
coverage/
.nyc_output/
```

### Python
```gitignore
__pycache__/
*.py[cod]
*$py.class
.Python
venv/
.venv/
env/
.env
*.egg-info/
dist/
build/
.pytest_cache/
.coverage
htmlcov/
```

### Go
```gitignore
*.exe
*.exe~
*.dll
*.so
*.dylib
*.test
*.out
vendor/
go.work
```

### General
```gitignore
# IDE
.idea/
.vscode/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Secrets
.env
*.pem
*.key
secrets/
```

## Framework-Specific

### Next.js
```gitignore
.next/
out/
.vercel
```

### React Native
```gitignore
ios/Pods/
android/.gradle/
*.keystore
```

## Usage

1. Identify project type (language, framework)
2. Add language-specific patterns
3. Add framework-specific patterns
4. Add IDE and OS patterns
5. Add any project-specific exclusions
