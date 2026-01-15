---
name: accessibility-checker
description: Check and improve web accessibility. Use when the user needs to make websites accessible, fix WCAG violations, or add ARIA attributes.
---

# Accessibility Checker

Ensure web content is accessible to all users.

## WCAG Checklist

### Perceivable

```html
<!-- Images need alt text -->
<img src="logo.png" alt="Company Name">

<!-- Decorative images -->
<img src="decoration.png" alt="" role="presentation">

<!-- Color contrast: 4.5:1 for normal text, 3:1 for large text -->
<p style="color: #595959; background: #fff;">Sufficient contrast</p>

<!-- Don't rely on color alone -->
<span class="error" aria-label="Error">
  <span class="error-icon">!</span> Error message
</span>
```

### Operable

```html
<!-- Keyboard navigation -->
<button onClick={handleClick}>Click me</button> <!-- Good -->
<div onClick={handleClick}>Click me</div> <!-- Bad -->

<!-- Skip link -->
<a href="#main-content" class="skip-link">
  Skip to main content
</a>

<!-- Focus visible -->
<style>
  button:focus {
    outline: 2px solid #3b82f6;
    outline-offset: 2px;
  }
</style>

<!-- Focus trap for modals -->
<div role="dialog" aria-modal="true" aria-labelledby="dialog-title">
  <h2 id="dialog-title">Dialog Title</h2>
</div>
```

### Understandable

```html
<!-- Form labels -->
<label for="email">Email Address</label>
<input id="email" type="email" aria-describedby="email-help">
<span id="email-help">We'll never share your email.</span>

<!-- Error messages -->
<input
  id="email"
  type="email"
  aria-invalid="true"
  aria-describedby="email-error"
>
<span id="email-error" role="alert">
  Please enter a valid email address
</span>

<!-- Language -->
<html lang="en">
```

### Robust

```html
<!-- Semantic HTML -->
<nav aria-label="Main navigation">
  <ul>
    <li><a href="/">Home</a></li>
    <li><a href="/about">About</a></li>
  </ul>
</nav>

<main id="main-content">
  <article>
    <header>
      <h1>Article Title</h1>
    </header>
    <section>...</section>
  </article>
</main>
```

## ARIA Patterns

```html
<!-- Tabs -->
<div role="tablist">
  <button role="tab" aria-selected="true" aria-controls="panel-1">Tab 1</button>
  <button role="tab" aria-selected="false" aria-controls="panel-2">Tab 2</button>
</div>
<div role="tabpanel" id="panel-1">Content 1</div>
<div role="tabpanel" id="panel-2" hidden>Content 2</div>

<!-- Accordion -->
<button
  aria-expanded="true"
  aria-controls="section-1"
>
  Section 1
</button>
<div id="section-1">Content</div>

<!-- Live regions -->
<div aria-live="polite" aria-atomic="true">
  {notification}
</div>

<!-- Progress -->
<div role="progressbar" aria-valuenow="50" aria-valuemin="0" aria-valuemax="100">
  50%
</div>
```

## Testing Tools

```bash
# axe-core
npm install @axe-core/cli
axe https://example.com

# Lighthouse
lighthouse https://example.com --only-categories=accessibility

# pa11y
npx pa11y https://example.com
```

## React Accessibility

```jsx
// Focus management
const inputRef = useRef();
useEffect(() => {
  inputRef.current?.focus();
}, []);

// Announce to screen readers
<div role="status" aria-live="polite">
  {message}
</div>
```
