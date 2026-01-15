---
name: dependency-updater
description: Analyze and update project dependencies safely. Use when the user wants to update packages, check for outdated dependencies, or manage version upgrades.
---

# Dependency Updater

Safely analyze and update project dependencies with risk assessment.

## Supported Package Managers

| Language | Package Manager | Lock File |
|----------|-----------------|-----------|
| JavaScript | npm/yarn/pnpm | package-lock.json, yarn.lock |
| Python | pip/poetry | requirements.txt, poetry.lock |
| Go | go mod | go.sum |
| Rust | cargo | Cargo.lock |
| Ruby | bundler | Gemfile.lock |

## Update Process

1. **Audit current state** - List all dependencies and versions
2. **Check for updates** - Identify outdated packages
3. **Assess risk** - Evaluate breaking change potential
4. **Update strategically** - Start with patch, then minor, then major

## Commands by Manager

### npm
```bash
npm outdated                    # Check outdated
npm update                      # Update within semver
npm install package@latest      # Update to latest
```

### Python
```bash
pip list --outdated             # Check outdated
pip install --upgrade package   # Update package
```

### Go
```bash
go list -u -m all              # Check outdated
go get -u ./...                # Update all
```

## Risk Assessment

| Update Type | Risk Level | Action |
|-------------|------------|--------|
| Patch (1.0.x) | Low | Usually safe to update |
| Minor (1.x.0) | Medium | Check changelog |
| Major (x.0.0) | High | Read migration guide |

## Output Format

```markdown
## Dependency Update Report

### Safe Updates (patch)
- lodash: 4.17.20 → 4.17.21
- axios: 1.4.0 → 1.4.1

### Recommended Updates (minor)
- react: 18.2.0 → 18.3.0 (check changelog)

### Breaking Updates (major)
- typescript: 4.9.5 → 5.0.0 (migration required)
```
