---
name: queue-worker
description: Implement background job queues and workers. Use when the user needs to process tasks asynchronously, handle long-running jobs, or implement job scheduling.
---

# Queue Worker

Implement background job processing with queues.

## Queue Systems

| System | Language | Protocol |
|--------|----------|----------|
| Bull | Node.js | Redis |
| Celery | Python | Redis/RabbitMQ |
| Sidekiq | Ruby | Redis |
| RabbitMQ | Any | AMQP |

## Bull (Node.js)

```javascript
import Queue from 'bull';

const emailQueue = new Queue('emails', {
  redis: process.env.REDIS_URL
});

// Add job to queue
await emailQueue.add('welcome-email', {
  userId: 123,
  email: 'user@example.com',
}, {
  attempts: 3,
  backoff: { type: 'exponential', delay: 2000 },
  removeOnComplete: true,
});

// Process jobs
emailQueue.process('welcome-email', async (job) => {
  const { userId, email } = job.data;
  await sendWelcomeEmail(email);
  return { sent: true };
});

// Event handlers
emailQueue.on('completed', (job, result) => {
  console.log(`Job ${job.id} completed:`, result);
});

emailQueue.on('failed', (job, error) => {
  console.error(`Job ${job.id} failed:`, error);
});
```

## Celery (Python)

```python
from celery import Celery

app = Celery('tasks', broker='redis://localhost:6379/0')

@app.task(bind=True, max_retries=3)
def send_email(self, user_id, email):
    try:
        # Send email logic
        return {'sent': True}
    except Exception as e:
        self.retry(exc=e, countdown=60)

# Call the task
send_email.delay(123, 'user@example.com')

# With options
send_email.apply_async(
    args=[123, 'user@example.com'],
    countdown=60,  # Delay 60 seconds
    expires=3600,  # Expire after 1 hour
)
```

## Job Patterns

| Pattern | Use Case |
|---------|----------|
| Fire and forget | Email, notifications |
| Scheduled jobs | Reports, cleanup |
| Rate-limited | API calls |
| Priority queues | Critical vs normal |
| Dead letter | Failed job handling |

## Scheduled Jobs

```javascript
// Run every hour
emailQueue.add('digest', {}, {
  repeat: { cron: '0 * * * *' }
});

// Run at specific time
emailQueue.add('report', {}, {
  delay: new Date('2024-01-15').getTime() - Date.now()
});
```
