---
name: tailwind-component-builder
description: Build UI components with Tailwind CSS. Use when the user needs to create styled components, design layouts, or implement Tailwind-based designs.
---

# Tailwind Component Builder

Create beautiful UI components with Tailwind CSS.

## Button Components

```jsx
// Primary Button
<button className="px-4 py-2 bg-blue-600 text-white font-medium rounded-lg hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 transition-colors">
  Primary Button
</button>

// Secondary Button
<button className="px-4 py-2 bg-gray-200 text-gray-800 font-medium rounded-lg hover:bg-gray-300 focus:outline-none focus:ring-2 focus:ring-gray-500 focus:ring-offset-2 transition-colors">
  Secondary Button
</button>

// Outline Button
<button className="px-4 py-2 border-2 border-blue-600 text-blue-600 font-medium rounded-lg hover:bg-blue-50 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 transition-colors">
  Outline Button
</button>

// Button Sizes
<button className="px-3 py-1.5 text-sm ...">Small</button>
<button className="px-4 py-2 text-base ...">Medium</button>
<button className="px-6 py-3 text-lg ...">Large</button>
```

## Card Component

```jsx
<div className="bg-white rounded-xl shadow-lg overflow-hidden max-w-sm">
  <img
    src="image.jpg"
    alt="Card image"
    className="w-full h-48 object-cover"
  />
  <div className="p-6">
    <span className="text-xs font-semibold text-blue-600 uppercase tracking-wide">
      Category
    </span>
    <h3 className="mt-2 text-xl font-bold text-gray-900">
      Card Title
    </h3>
    <p className="mt-2 text-gray-600 line-clamp-3">
      This is a description that might be long and need truncating.
    </p>
    <div className="mt-4 flex items-center justify-between">
      <span className="text-lg font-bold text-gray-900">$99.00</span>
      <button className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700">
        Buy Now
      </button>
    </div>
  </div>
</div>
```

## Form Input

```jsx
<div className="space-y-2">
  <label className="block text-sm font-medium text-gray-700">
    Email Address
  </label>
  <input
    type="email"
    className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-blue-500 outline-none transition-shadow"
    placeholder="you@example.com"
  />
  <p className="text-sm text-gray-500">We'll never share your email.</p>
</div>

// Error state
<input className="... border-red-500 focus:ring-red-500 focus:border-red-500" />
<p className="text-sm text-red-600">Please enter a valid email.</p>
```

## Navigation

```jsx
<nav className="bg-white shadow">
  <div className="max-w-7xl mx-auto px-4">
    <div className="flex justify-between h-16">
      <div className="flex items-center">
        <span className="text-xl font-bold text-blue-600">Logo</span>
      </div>
      <div className="hidden md:flex items-center space-x-8">
        <a href="#" className="text-gray-600 hover:text-gray-900">Home</a>
        <a href="#" className="text-gray-600 hover:text-gray-900">About</a>
        <a href="#" className="text-gray-600 hover:text-gray-900">Contact</a>
        <button className="px-4 py-2 bg-blue-600 text-white rounded-lg">
          Sign Up
        </button>
      </div>
    </div>
  </div>
</nav>
```

## Responsive Grid

```jsx
<div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
  {items.map(item => (
    <div key={item.id} className="bg-white p-4 rounded-lg shadow">
      {item.name}
    </div>
  ))}
</div>
```

## Dark Mode

```jsx
<div className="bg-white dark:bg-gray-800 text-gray-900 dark:text-white">
  <h1 className="text-gray-900 dark:text-white">Title</h1>
  <p className="text-gray-600 dark:text-gray-300">Description</p>
</div>
```
