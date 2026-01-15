---
name: jsdoc-generator
description: Generate JSDoc comments for JavaScript/TypeScript code. Use when the user needs to document functions, classes, or modules with JSDoc annotations.
---

# JSDoc Generator

Create comprehensive JSDoc documentation for JavaScript code.

## Function Documentation

```javascript
/**
 * Calculate the total price including tax and discounts.
 *
 * @param {number} subtotal - The pre-tax amount in dollars
 * @param {Object} options - Calculation options
 * @param {number} [options.taxRate=0.1] - Tax rate as decimal (default: 10%)
 * @param {number} [options.discount=0] - Discount amount in dollars
 * @param {boolean} [options.roundUp=false] - Whether to round up the result
 * @returns {number} The final price after tax and discounts
 * @throws {RangeError} If subtotal is negative
 *
 * @example
 * // Basic usage
 * calculateTotal(100);
 * // Returns: 110
 *
 * @example
 * // With options
 * calculateTotal(100, { taxRate: 0.08, discount: 10 });
 * // Returns: 98
 */
function calculateTotal(subtotal, options = {}) {
  const { taxRate = 0.1, discount = 0, roundUp = false } = options;

  if (subtotal < 0) {
    throw new RangeError('Subtotal cannot be negative');
  }

  const total = subtotal * (1 + taxRate) - discount;
  return roundUp ? Math.ceil(total) : total;
}
```

## Class Documentation

```javascript
/**
 * Represents a user in the system.
 *
 * @class
 * @classdesc Handles user data and authentication state.
 *
 * @example
 * const user = new User({ email: 'john@example.com' });
 * await user.authenticate('password123');
 */
class User {
  /**
   * Create a new User instance.
   *
   * @param {Object} data - User data
   * @param {string} data.email - User's email address
   * @param {string} [data.name] - User's display name
   */
  constructor({ email, name }) {
    /** @type {string} */
    this.email = email;

    /** @type {string|undefined} */
    this.name = name;

    /** @type {boolean} @private */
    this._authenticated = false;
  }

  /**
   * Authenticate the user with a password.
   *
   * @async
   * @param {string} password - The password to verify
   * @returns {Promise<boolean>} True if authentication succeeded
   * @fires User#authenticated
   */
  async authenticate(password) {
    // Implementation
  }
}
```

## TypeScript with JSDoc

```typescript
/**
 * User role enumeration.
 * @typedef {'admin' | 'user' | 'guest'} UserRole
 */

/**
 * @typedef {Object} UserConfig
 * @property {string} email - User email
 * @property {UserRole} role - User role
 * @property {string[]} [permissions] - Optional permissions list
 */

/**
 * Create a new user.
 * @param {UserConfig} config - User configuration
 * @returns {User} The created user
 */
function createUser(config) {}
```

## Common Tags

| Tag | Purpose |
|-----|---------|
| @param | Document parameter |
| @returns | Document return value |
| @throws | Document exceptions |
| @example | Add usage example |
| @deprecated | Mark as deprecated |
| @see | Link to related |
| @since | Version introduced |
