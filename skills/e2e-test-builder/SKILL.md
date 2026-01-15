---
name: e2e-test-builder
description: Build end-to-end tests with Playwright or Cypress. Use when the user needs to test user flows, browser interactions, or full application functionality.
---

# E2E Test Builder

Create end-to-end tests for web applications.

## Playwright Tests

```typescript
import { test, expect } from '@playwright/test';

test.describe('User Authentication', () => {
  test('should login successfully', async ({ page }) => {
    await page.goto('/login');

    await page.fill('[data-testid="email"]', 'user@example.com');
    await page.fill('[data-testid="password"]', 'password123');
    await page.click('[data-testid="submit"]');

    await expect(page).toHaveURL('/dashboard');
    await expect(page.locator('[data-testid="welcome"]')).toContainText('Welcome');
  });

  test('should show error for invalid credentials', async ({ page }) => {
    await page.goto('/login');

    await page.fill('[data-testid="email"]', 'wrong@example.com');
    await page.fill('[data-testid="password"]', 'wrongpass');
    await page.click('[data-testid="submit"]');

    await expect(page.locator('[data-testid="error"]')).toBeVisible();
    await expect(page.locator('[data-testid="error"]')).toContainText('Invalid');
  });
});

test.describe('Shopping Cart', () => {
  test.beforeEach(async ({ page }) => {
    // Login before each test
    await page.goto('/login');
    await page.fill('[data-testid="email"]', 'user@example.com');
    await page.fill('[data-testid="password"]', 'password123');
    await page.click('[data-testid="submit"]');
    await page.waitForURL('/dashboard');
  });

  test('should add item to cart', async ({ page }) => {
    await page.goto('/products');
    await page.click('[data-testid="product-1"] >> text=Add to Cart');

    await expect(page.locator('[data-testid="cart-count"]')).toHaveText('1');
  });

  test('should complete checkout', async ({ page }) => {
    await page.goto('/cart');
    await page.click('text=Checkout');

    // Fill shipping info
    await page.fill('#address', '123 Main St');
    await page.fill('#city', 'New York');
    await page.selectOption('#state', 'NY');
    await page.click('text=Continue');

    // Fill payment (test card)
    await page.fill('#card', '4242424242424242');
    await page.fill('#expiry', '12/25');
    await page.fill('#cvc', '123');
    await page.click('text=Place Order');

    await expect(page.locator('h1')).toContainText('Order Confirmed');
  });
});
```

## Cypress Tests

```javascript
describe('User Authentication', () => {
  it('should login successfully', () => {
    cy.visit('/login');

    cy.get('[data-testid="email"]').type('user@example.com');
    cy.get('[data-testid="password"]').type('password123');
    cy.get('[data-testid="submit"]').click();

    cy.url().should('include', '/dashboard');
    cy.get('[data-testid="welcome"]').should('contain', 'Welcome');
  });
});

// Custom commands
Cypress.Commands.add('login', (email, password) => {
  cy.session([email, password], () => {
    cy.visit('/login');
    cy.get('[data-testid="email"]').type(email);
    cy.get('[data-testid="password"]').type(password);
    cy.get('[data-testid="submit"]').click();
    cy.url().should('include', '/dashboard');
  });
});

// Usage
beforeEach(() => {
  cy.login('user@example.com', 'password123');
});
```

## Best Practices

| Practice | Description |
|----------|-------------|
| Use data-testid | Stable selectors |
| Isolate tests | Each test independent |
| Mock external | Mock third-party APIs |
| Wait properly | Use proper assertions |
| Clean state | Reset between tests |
