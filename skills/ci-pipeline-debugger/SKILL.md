---
name: ci-pipeline-debugger
description: Debug CI/CD pipeline failures. Use when the user has failing builds, test failures in CI, or deployment issues.
---

# CI Pipeline Debugger

Troubleshoot and fix CI/CD pipeline failures.

## Common Failure Categories

| Category | Symptoms | Solutions |
|----------|----------|-----------|
| Dependencies | npm install fails | Clear cache, check versions |
| Tests | Flaky failures | Add retries, fix race conditions |
| Build | Compilation errors | Check code, environment |
| Deployment | Connection failures | Check credentials, networking |
| Resources | Out of memory | Increase limits, optimize |

## Debugging Strategies

### 1. Reproduce Locally
```bash
# Match CI environment
docker run -it --rm \
  -v $(pwd):/app \
  -w /app \
  node:20 \
  bash -c "npm ci && npm test"
```

### 2. Add Debug Output
```yaml
# GitHub Actions
- name: Debug info
  run: |
    echo "Node version: $(node -v)"
    echo "npm version: $(npm -v)"
    echo "Working directory: $(pwd)"
    ls -la
    cat package.json

- name: Run tests with verbose
  run: npm test -- --verbose
  env:
    DEBUG: '*'
```

### 3. SSH into Runner (GitHub Actions)
```yaml
- name: Setup tmate session
  uses: mxschmitt/action-tmate@v3
  if: failure()
```

## Common Fixes

### Flaky Tests
```javascript
// Add retry logic
jest.retryTimes(3);

// Increase timeout
jest.setTimeout(30000);

// Wait for async operations
await waitFor(() => expect(element).toBeVisible());
```

### Dependency Issues
```bash
# Clear npm cache
npm cache clean --force
rm -rf node_modules package-lock.json
npm install

# Use exact versions
npm ci --prefer-offline
```

### Environment Variables
```yaml
- name: Check env vars
  run: |
    if [ -z "$API_KEY" ]; then
      echo "Error: API_KEY not set"
      exit 1
    fi
```

### Resource Limits
```yaml
jobs:
  build:
    runs-on: ubuntu-latest
    env:
      NODE_OPTIONS: "--max-old-space-size=4096"
```

## Artifact Collection

```yaml
- name: Upload logs on failure
  if: failure()
  uses: actions/upload-artifact@v4
  with:
    name: debug-logs
    path: |
      logs/
      coverage/
```
