---
name: test-coverage-analyzer
description: Analyze and improve test coverage. Use when the user needs to measure code coverage, identify untested code, or improve test quality.
---

# Test Coverage Analyzer

Measure and improve code test coverage.

## Jest Coverage

```bash
# Run with coverage
npm test -- --coverage

# Coverage thresholds
npm test -- --coverage --coverageThreshold='{"global":{"branches":80,"functions":80,"lines":80}}'
```

### jest.config.js

```javascript
module.exports = {
  collectCoverage: true,
  collectCoverageFrom: [
    'src/**/*.{js,jsx,ts,tsx}',
    '!src/**/*.d.ts',
    '!src/index.ts',
    '!src/**/*.stories.{js,jsx,ts,tsx}',
  ],
  coverageThreshold: {
    global: {
      branches: 80,
      functions: 80,
      lines: 80,
      statements: 80,
    },
  },
  coverageReporters: ['text', 'lcov', 'html'],
};
```

## Coverage Report Example

```
------------------|---------|----------|---------|---------|-------------------
File              | % Stmts | % Branch | % Funcs | % Lines | Uncovered Line #s
------------------|---------|----------|---------|---------|-------------------
All files         |   85.71 |    72.22 |   88.89 |   85.71 |
 src/             |   85.71 |    72.22 |   88.89 |   85.71 |
  auth.ts         |   92.31 |    83.33 |     100 |   92.31 | 45
  user.ts         |   78.57 |       60 |   77.78 |   78.57 | 23,34,56-58
  utils.ts        |     100 |      100 |     100 |     100 |
------------------|---------|----------|---------|---------|-------------------
```

## Python (pytest-cov)

```bash
# Run with coverage
pytest --cov=src --cov-report=html

# With threshold
pytest --cov=src --cov-fail-under=80
```

### pyproject.toml

```toml
[tool.coverage.run]
source = ["src"]
omit = ["*/__init__.py", "*/tests/*"]

[tool.coverage.report]
exclude_lines = [
    "pragma: no cover",
    "if TYPE_CHECKING:",
    "raise NotImplementedError",
]
fail_under = 80
```

## Go Coverage

```bash
# Run with coverage
go test -cover ./...

# Generate HTML report
go test -coverprofile=coverage.out ./...
go tool cover -html=coverage.out -o coverage.html

# Show uncovered lines
go tool cover -func=coverage.out
```

## Coverage Types

| Type | Description |
|------|-------------|
| Line | Lines executed |
| Branch | Decision paths taken |
| Function | Functions called |
| Statement | Statements executed |

## Improving Coverage

```javascript
// Identify untested code
// 1. Check coverage report for red lines
// 2. Add tests for edge cases

// Before: 60% coverage
function divide(a, b) {
  if (b === 0) {
    throw new Error('Division by zero');  // Not tested
  }
  return a / b;
}

// After: 100% coverage
describe('divide', () => {
  it('divides two numbers', () => {
    expect(divide(10, 2)).toBe(5);
  });

  it('throws on division by zero', () => {
    expect(() => divide(10, 0)).toThrow('Division by zero');
  });
});
```

## CI Integration

```yaml
- name: Run tests with coverage
  run: npm test -- --coverage

- name: Upload coverage
  uses: codecov/codecov-action@v3
  with:
    files: ./coverage/lcov.info
    fail_ci_if_error: true
```
