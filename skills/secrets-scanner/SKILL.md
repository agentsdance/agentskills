---
name: secrets-scanner
description: Scan code for exposed secrets and credentials. Use when the user needs to find leaked API keys, passwords, or sensitive data in repositories.
---

# Secrets Scanner

Detect exposed secrets and credentials in code.

## Common Secret Patterns

| Type | Pattern Example |
|------|-----------------|
| AWS Key | `AKIA[0-9A-Z]{16}` |
| GitHub Token | `ghp_[a-zA-Z0-9]{36}` |
| Slack Token | `xox[baprs]-[0-9a-zA-Z]{10,}` |
| Private Key | `-----BEGIN RSA PRIVATE KEY-----` |
| Generic API Key | `api[_-]?key.*['\"][0-9a-zA-Z]{16,}` |

## Using Gitleaks

```bash
# Install
brew install gitleaks

# Scan repository
gitleaks detect --source . --verbose

# Scan with baseline (ignore known issues)
gitleaks detect --baseline-path .gitleaks-baseline.json

# Pre-commit hook
gitleaks protect --staged
```

## Custom Regex Patterns

```yaml
# .gitleaks.toml
[[rules]]
id = "custom-api-key"
description = "Custom API Key"
regex = '''(?i)my_service_api_key\s*[=:]\s*['"]([a-zA-Z0-9]{32})['"]'''
tags = ["api", "custom"]

[[rules]]
id = "internal-secret"
description = "Internal Service Secret"
regex = '''INTERNAL_SECRET_[A-Z]+\s*=\s*['"](.+)['"]'''
```

## Git History Scan

```bash
# Scan entire history
gitleaks detect --source . --log-opts="--all"

# Search specific commits
git log -p --all -S 'API_KEY' -- '*.js'

# Find secrets in specific file history
git log -p --follow -- config.js | grep -i "password\|secret\|key"
```

## Remediation Steps

1. **Revoke the secret** - Immediately invalidate the exposed credential
2. **Remove from history** - Use BFG or git-filter-repo
3. **Rotate credentials** - Generate new secrets
4. **Update references** - Update all systems using the old secret
5. **Add prevention** - Set up pre-commit hooks

## Remove from Git History

```bash
# Using BFG
bfg --replace-text passwords.txt

# Using git-filter-repo
git filter-repo --invert-paths --path secrets.txt

# Force push (coordinate with team!)
git push --force
```

## Pre-commit Hook

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.18.0
    hooks:
      - id: gitleaks
```

## Prevention Checklist

- [ ] Use environment variables for secrets
- [ ] Add .env to .gitignore
- [ ] Set up pre-commit scanning
- [ ] Enable secret scanning in GitHub
- [ ] Review CI/CD for exposed secrets
- [ ] Audit third-party integrations
