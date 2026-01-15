---
name: webhook-handler
description: Implement webhook receivers and handlers. Use when the user needs to receive webhooks from external services, validate signatures, or process webhook events.
---

# Webhook Handler

Receive and process webhooks from external services.

## Webhook Architecture

```
External Service → Your Server → Process Event → Respond 2xx
                       ↓
              Signature Validation
                       ↓
                 Event Routing
                       ↓
               Background Processing
```

## Express Webhook Handler

```javascript
import express from 'express';
import crypto from 'crypto';

const app = express();

// Raw body needed for signature verification
app.post('/webhooks/stripe',
  express.raw({ type: 'application/json' }),
  async (req, res) => {
    const signature = req.headers['stripe-signature'];

    try {
      const event = verifyStripeSignature(req.body, signature);
      await processEvent(event);
      res.status(200).json({ received: true });
    } catch (error) {
      console.error('Webhook error:', error);
      res.status(400).json({ error: error.message });
    }
  }
);
```

## Signature Verification

### Stripe
```javascript
import Stripe from 'stripe';
const stripe = new Stripe(process.env.STRIPE_SECRET_KEY);

function verifyStripeSignature(payload, signature) {
  return stripe.webhooks.constructEvent(
    payload,
    signature,
    process.env.STRIPE_WEBHOOK_SECRET
  );
}
```

### GitHub
```javascript
function verifyGitHubSignature(payload, signature) {
  const hmac = crypto.createHmac('sha256', process.env.GITHUB_WEBHOOK_SECRET);
  const digest = 'sha256=' + hmac.update(payload).digest('hex');
  return crypto.timingSafeEqual(
    Buffer.from(signature),
    Buffer.from(digest)
  );
}
```

## Event Processing

```javascript
const handlers = {
  'payment_intent.succeeded': handlePaymentSuccess,
  'customer.subscription.created': handleNewSubscription,
  'customer.subscription.deleted': handleCancellation,
};

async function processEvent(event) {
  const handler = handlers[event.type];
  if (handler) {
    await handler(event.data.object);
  }
}
```

## Best Practices

| Practice | Description |
|----------|-------------|
| Respond quickly | Return 2xx before processing |
| Idempotency | Handle duplicate events |
| Retry handling | Events may be sent multiple times |
| Logging | Log all webhook events |
| Queue processing | Use background jobs |
