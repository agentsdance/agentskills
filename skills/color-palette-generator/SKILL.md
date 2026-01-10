---
name: color-palette-generator
description: Generate color palettes and color schemes. Use when the user needs to create color systems, design themes, or choose complementary colors.
---

# Color Palette Generator

Create harmonious color palettes for design systems.

## Color Theory Schemes

### Complementary
Colors opposite on the color wheel.
```javascript
const primary = '#3b82f6';      // Blue
const complementary = '#f6923b'; // Orange
```

### Analogous
Colors adjacent on the color wheel.
```javascript
const colors = {
  primary: '#3b82f6',    // Blue
  analogous1: '#6366f1', // Indigo
  analogous2: '#06b6d4', // Cyan
};
```

### Triadic
Three colors equally spaced.
```javascript
const colors = {
  primary: '#3b82f6',   // Blue
  triadic1: '#f63b82',  // Pink
  triadic2: '#82f63b',  // Green
};
```

## Tailwind Color Palette

```javascript
// tailwind.config.js
module.exports = {
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#eff6ff',
          100: '#dbeafe',
          200: '#bfdbfe',
          300: '#93c5fd',
          400: '#60a5fa',
          500: '#3b82f6',  // Base
          600: '#2563eb',
          700: '#1d4ed8',
          800: '#1e40af',
          900: '#1e3a8a',
        },
        neutral: {
          50: '#fafafa',
          100: '#f5f5f5',
          200: '#e5e5e5',
          300: '#d4d4d4',
          400: '#a3a3a3',
          500: '#737373',
          600: '#525252',
          700: '#404040',
          800: '#262626',
          900: '#171717',
        },
      },
    },
  },
};
```

## CSS Custom Properties

```css
:root {
  /* Brand colors */
  --color-primary: #3b82f6;
  --color-primary-light: #60a5fa;
  --color-primary-dark: #2563eb;

  /* Semantic colors */
  --color-success: #10b981;
  --color-warning: #f59e0b;
  --color-error: #ef4444;
  --color-info: #3b82f6;

  /* Neutrals */
  --color-gray-50: #f9fafb;
  --color-gray-100: #f3f4f6;
  --color-gray-200: #e5e7eb;
  --color-gray-500: #6b7280;
  --color-gray-900: #111827;

  /* Background & text */
  --color-bg: var(--color-gray-50);
  --color-text: var(--color-gray-900);
}

/* Dark mode */
[data-theme="dark"] {
  --color-bg: var(--color-gray-900);
  --color-text: var(--color-gray-50);
}
```

## Generating Shades

```javascript
// Generate tints and shades from a base color
function generatePalette(hex) {
  const hsl = hexToHSL(hex);

  return {
    50: hslToHex(hsl.h, hsl.s * 0.3, 97),
    100: hslToHex(hsl.h, hsl.s * 0.5, 94),
    200: hslToHex(hsl.h, hsl.s * 0.7, 86),
    300: hslToHex(hsl.h, hsl.s * 0.8, 76),
    400: hslToHex(hsl.h, hsl.s * 0.9, 64),
    500: hex,  // Base color
    600: hslToHex(hsl.h, hsl.s, hsl.l * 0.85),
    700: hslToHex(hsl.h, hsl.s, hsl.l * 0.7),
    800: hslToHex(hsl.h, hsl.s, hsl.l * 0.55),
    900: hslToHex(hsl.h, hsl.s, hsl.l * 0.4),
  };
}
```

## Contrast Checking

```javascript
function getContrastRatio(color1, color2) {
  const l1 = getLuminance(color1);
  const l2 = getLuminance(color2);
  const lighter = Math.max(l1, l2);
  const darker = Math.min(l1, l2);
  return (lighter + 0.05) / (darker + 0.05);
}

// WCAG requirements:
// - Normal text: 4.5:1
// - Large text: 3:1
// - UI components: 3:1
```
