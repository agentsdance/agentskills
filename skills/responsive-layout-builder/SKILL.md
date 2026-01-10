---
name: responsive-layout-builder
description: Build responsive layouts for all screen sizes. Use when the user needs to create mobile-first designs, flexbox/grid layouts, or adaptive interfaces.
---

# Responsive Layout Builder

Create layouts that work on all screen sizes.

## Breakpoints (Tailwind)

| Breakpoint | Min Width | CSS |
|------------|-----------|-----|
| sm | 640px | @media (min-width: 640px) |
| md | 768px | @media (min-width: 768px) |
| lg | 1024px | @media (min-width: 1024px) |
| xl | 1280px | @media (min-width: 1280px) |
| 2xl | 1536px | @media (min-width: 1536px) |

## Responsive Navigation

```jsx
<nav className="bg-white shadow">
  <div className="max-w-7xl mx-auto px-4">
    <div className="flex justify-between items-center h-16">
      <span className="font-bold text-xl">Logo</span>

      {/* Desktop menu */}
      <div className="hidden md:flex space-x-8">
        <a href="#" className="text-gray-600 hover:text-gray-900">Home</a>
        <a href="#" className="text-gray-600 hover:text-gray-900">About</a>
        <a href="#" className="text-gray-600 hover:text-gray-900">Contact</a>
      </div>

      {/* Mobile menu button */}
      <button className="md:hidden p-2">
        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
        </svg>
      </button>
    </div>
  </div>

  {/* Mobile menu */}
  <div className="md:hidden">
    <div className="px-2 pt-2 pb-3 space-y-1">
      <a href="#" className="block px-3 py-2 text-gray-600">Home</a>
      <a href="#" className="block px-3 py-2 text-gray-600">About</a>
      <a href="#" className="block px-3 py-2 text-gray-600">Contact</a>
    </div>
  </div>
</nav>
```

## Responsive Grid

```jsx
{/* Cards grid - 1 col mobile, 2 cols tablet, 3-4 cols desktop */}
<div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4 md:gap-6">
  {items.map(item => (
    <div key={item.id} className="bg-white rounded-lg shadow p-4">
      {item.name}
    </div>
  ))}
</div>
```

## Holy Grail Layout

```jsx
<div className="min-h-screen flex flex-col">
  {/* Header */}
  <header className="h-16 bg-white shadow">Header</header>

  {/* Main content with sidebar */}
  <div className="flex-1 flex flex-col md:flex-row">
    {/* Sidebar - hidden on mobile */}
    <aside className="hidden md:block w-64 bg-gray-100 p-4">
      Sidebar
    </aside>

    {/* Main content */}
    <main className="flex-1 p-4 md:p-6">
      Main Content
    </main>
  </div>

  {/* Footer */}
  <footer className="bg-gray-800 text-white p-4">Footer</footer>
</div>
```

## CSS Grid Layout

```css
.dashboard {
  display: grid;
  grid-template-columns: 1fr;
  grid-template-rows: auto 1fr auto;
  gap: 1rem;
}

@media (min-width: 768px) {
  .dashboard {
    grid-template-columns: 250px 1fr;
    grid-template-rows: auto 1fr;
  }

  .header {
    grid-column: 1 / -1;
  }
}
```

## Flexbox Patterns

```css
/* Center content */
.center {
  display: flex;
  justify-content: center;
  align-items: center;
}

/* Space between */
.space-between {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

/* Wrap on small screens */
.flex-wrap {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}

.flex-wrap > * {
  flex: 1 1 300px; /* Grow, shrink, min-width */
}
```
