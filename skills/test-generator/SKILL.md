---
name: test-generator
description: Generate comprehensive unit tests for code. Use when the user wants to create tests, improve test coverage, or set up testing infrastructure.
---

# Test Generator

Generate thorough unit tests with good coverage patterns.

## Testing Frameworks

| Language | Framework | Runner |
|----------|-----------|--------|
| JavaScript | Jest, Vitest | npm test |
| Python | pytest, unittest | pytest |
| Go | testing | go test |
| Rust | built-in | cargo test |
| Java | JUnit | mvn test |

## Test Structure (AAA Pattern)

```javascript
describe('Calculator', () => {
  describe('add', () => {
    it('should add two positive numbers', () => {
      // Arrange
      const calc = new Calculator();

      // Act
      const result = calc.add(2, 3);

      // Assert
      expect(result).toBe(5);
    });
  });
});
```

## Test Cases to Generate

| Category | Examples |
|----------|----------|
| Happy path | Normal expected inputs |
| Edge cases | Empty, null, boundary values |
| Error cases | Invalid inputs, exceptions |
| Type coercion | Mixed types, conversions |

## Example Generated Tests

```python
import pytest
from calculator import divide

class TestDivide:
    def test_divide_positive_numbers(self):
        assert divide(10, 2) == 5

    def test_divide_negative_numbers(self):
        assert divide(-10, 2) == -5

    def test_divide_by_zero_raises_error(self):
        with pytest.raises(ZeroDivisionError):
            divide(10, 0)

    def test_divide_returns_float(self):
        assert divide(7, 2) == 3.5

    def test_divide_with_zero_numerator(self):
        assert divide(0, 5) == 0
```

## Mocking

```javascript
jest.mock('./api');

it('fetches user data', async () => {
  api.getUser.mockResolvedValue({ id: 1, name: 'Test' });

  const user = await fetchUser(1);

  expect(api.getUser).toHaveBeenCalledWith(1);
  expect(user.name).toBe('Test');
});
```
