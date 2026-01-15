---
name: analytics-tracker
description: Implement analytics and event tracking. Use when the user needs to add analytics to applications, track user events, or integrate with analytics platforms.
---

# Analytics Tracker

Implement event tracking and analytics integration.

## Google Analytics 4

```html
<!-- gtag.js -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXX');
</script>
```

```javascript
// Track events
gtag('event', 'purchase', {
  transaction_id: 'T12345',
  value: 99.99,
  currency: 'USD',
  items: [{
    item_id: 'SKU123',
    item_name: 'Product Name',
    price: 99.99,
    quantity: 1
  }]
});

// Track page views (SPA)
gtag('event', 'page_view', {
  page_title: 'Product Page',
  page_location: window.location.href
});
```

## Custom Analytics Service

```typescript
class Analytics {
  private queue: Event[] = [];
  private endpoint: string;

  constructor(endpoint: string) {
    this.endpoint = endpoint;
    this.setupAutoFlush();
    this.setupPageTracking();
  }

  track(event: string, properties?: Record<string, any>) {
    this.queue.push({
      event,
      properties,
      timestamp: new Date().toISOString(),
      sessionId: this.getSessionId(),
      userId: this.getUserId(),
      page: window.location.pathname,
      referrer: document.referrer,
    });

    if (this.queue.length >= 10) {
      this.flush();
    }
  }

  identify(userId: string, traits?: Record<string, any>) {
    localStorage.setItem('analytics_user_id', userId);
    this.track('identify', { userId, ...traits });
  }

  private async flush() {
    if (this.queue.length === 0) return;

    const events = [...this.queue];
    this.queue = [];

    await fetch(this.endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ events }),
      keepalive: true,
    });
  }

  private setupAutoFlush() {
    setInterval(() => this.flush(), 30000);
    window.addEventListener('beforeunload', () => this.flush());
  }

  private setupPageTracking() {
    // Track initial page view
    this.track('page_view');

    // Track SPA navigation
    window.addEventListener('popstate', () => {
      this.track('page_view');
    });
  }
}

export const analytics = new Analytics('/api/analytics');
```

## React Hook

```jsx
function useAnalytics() {
  const track = useCallback((event, properties) => {
    analytics.track(event, properties);
  }, []);

  return { track };
}

// Usage
function ProductPage({ product }) {
  const { track } = useAnalytics();

  useEffect(() => {
    track('product_viewed', { productId: product.id });
  }, [product.id]);

  const handleAddToCart = () => {
    track('add_to_cart', { productId: product.id, price: product.price });
  };
}
```
