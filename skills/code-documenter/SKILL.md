---
name: code-documenter
description: Generate documentation for code including JSDoc, docstrings, and inline comments. Use when the user needs to add documentation, create API docs, or improve code readability.
---

# Code Documenter

Generate comprehensive documentation for code.

## Documentation Types

| Type | Purpose | Format |
|------|---------|--------|
| JSDoc | JavaScript/TypeScript | /** ... */ |
| Docstrings | Python | """...""" |
| GoDoc | Go | // Comment above |
| Rustdoc | Rust | /// or //! |

## JSDoc Example

```javascript
/**
 * Calculate the total price with tax and discounts.
 *
 * @param {number} subtotal - The pre-tax amount
 * @param {number} taxRate - Tax rate as decimal (e.g., 0.1 for 10%)
 * @param {Object} [options] - Optional settings
 * @param {number} [options.discount=0] - Discount amount
 * @param {boolean} [options.roundUp=false] - Whether to round up
 * @returns {number} The final price
 * @throws {Error} If subtotal is negative
 *
 * @example
 * calculateTotal(100, 0.1); // Returns 110
 * calculateTotal(100, 0.1, { discount: 10 }); // Returns 99
 */
function calculateTotal(subtotal, taxRate, options = {}) {
  // ...
}
```

## Python Docstring

```python
def calculate_total(subtotal: float, tax_rate: float, discount: float = 0) -> float:
    """
    Calculate the total price with tax and discounts.

    Args:
        subtotal: The pre-tax amount
        tax_rate: Tax rate as decimal (e.g., 0.1 for 10%)
        discount: Optional discount amount (default: 0)

    Returns:
        The final price after tax and discounts

    Raises:
        ValueError: If subtotal is negative

    Example:
        >>> calculate_total(100, 0.1)
        110.0
        >>> calculate_total(100, 0.1, discount=10)
        99.0
    """
    pass
```

## Documentation Checklist

- [ ] Function/method purpose
- [ ] Parameter descriptions with types
- [ ] Return value description
- [ ] Exceptions/errors that can be thrown
- [ ] Usage examples
- [ ] Edge cases and limitations
