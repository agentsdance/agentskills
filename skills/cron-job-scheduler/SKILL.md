---
name: cron-job-scheduler
description: Create and manage cron job schedules. Use when the user needs to schedule recurring tasks, understand cron syntax, or set up automated jobs.
---

# Cron Job Scheduler

Create and manage scheduled tasks with cron.

## Cron Syntax

```
┌───────────── minute (0-59)
│ ┌───────────── hour (0-23)
│ │ ┌───────────── day of month (1-31)
│ │ │ ┌───────────── month (1-12)
│ │ │ │ ┌───────────── day of week (0-6, Sunday=0)
│ │ │ │ │
* * * * * command
```

## Common Patterns

| Schedule | Cron Expression |
|----------|-----------------|
| Every minute | `* * * * *` |
| Every hour | `0 * * * *` |
| Every day at midnight | `0 0 * * *` |
| Every day at 3:30 AM | `30 3 * * *` |
| Every Monday at 9 AM | `0 9 * * 1` |
| Every weekday at 6 PM | `0 18 * * 1-5` |
| First of month at noon | `0 12 1 * *` |
| Every 15 minutes | `*/15 * * * *` |
| Every 6 hours | `0 */6 * * *` |

## Special Strings

| String | Equivalent |
|--------|------------|
| @yearly | `0 0 1 1 *` |
| @monthly | `0 0 1 * *` |
| @weekly | `0 0 * * 0` |
| @daily | `0 0 * * *` |
| @hourly | `0 * * * *` |
| @reboot | Run at startup |

## Managing Cron Jobs

```bash
# Edit crontab
crontab -e

# List crontabs
crontab -l

# Remove all crontabs
crontab -r
```

## Crontab Examples

```bash
# Backup database daily at 2 AM
0 2 * * * /scripts/backup.sh >> /var/log/backup.log 2>&1

# Clean temp files every hour
0 * * * * find /tmp -type f -mtime +1 -delete

# Send report every Monday at 9 AM
0 9 * * 1 /scripts/send_report.sh

# Health check every 5 minutes
*/5 * * * * curl -s https://api.example.com/health || echo "Health check failed" | mail -s "Alert" admin@example.com
```

## Node.js (node-cron)

```javascript
import cron from 'node-cron';

// Every day at midnight
cron.schedule('0 0 * * *', async () => {
  console.log('Running daily cleanup');
  await cleanupOldRecords();
});

// Every 5 minutes
cron.schedule('*/5 * * * *', () => {
  console.log('Health check');
});

// Validate cron expression
cron.validate('0 0 * * *'); // true
```

## Python (APScheduler)

```python
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

scheduler = BackgroundScheduler()

@scheduler.scheduled_job(CronTrigger(hour=2, minute=0))
def daily_backup():
    print("Running backup")

scheduler.start()
```

## Best Practices

- Always redirect output to logs
- Use absolute paths in scripts
- Set proper environment variables
- Add error handling and notifications
- Test scripts manually before scheduling
