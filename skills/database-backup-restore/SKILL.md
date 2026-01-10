---
name: database-backup-restore
description: Set up database backup and restore procedures. Use when the user needs to implement backup strategies, create restore scripts, or manage database snapshots.
---

# Database Backup & Restore

Implement reliable database backup and recovery procedures.

## PostgreSQL

### Backup
```bash
# Full database dump
pg_dump -h localhost -U postgres -d mydb -F c -f backup.dump

# Specific tables
pg_dump -h localhost -U postgres -d mydb -t users -t orders -F c -f partial.dump

# SQL format (plain text)
pg_dump -h localhost -U postgres -d mydb > backup.sql

# All databases
pg_dumpall -h localhost -U postgres > all_databases.sql

# With compression
pg_dump -h localhost -U postgres -d mydb | gzip > backup.sql.gz
```

### Restore
```bash
# Restore custom format
pg_restore -h localhost -U postgres -d mydb -c backup.dump

# Restore SQL format
psql -h localhost -U postgres -d mydb < backup.sql

# Create new database from backup
createdb -h localhost -U postgres mydb_restored
pg_restore -h localhost -U postgres -d mydb_restored backup.dump
```

## MySQL

### Backup
```bash
# Single database
mysqldump -u root -p mydb > backup.sql

# All databases
mysqldump -u root -p --all-databases > all_databases.sql

# With compression
mysqldump -u root -p mydb | gzip > backup.sql.gz
```

### Restore
```bash
mysql -u root -p mydb < backup.sql
gunzip < backup.sql.gz | mysql -u root -p mydb
```

## Automated Backup Script

```bash
#!/bin/bash
set -euo pipefail

DB_NAME="mydb"
BACKUP_DIR="/backups"
RETENTION_DAYS=30
DATE=$(date +%Y%m%d_%H%M%S)

# Create backup
pg_dump -h localhost -U postgres -d "$DB_NAME" -F c \
  -f "$BACKUP_DIR/${DB_NAME}_${DATE}.dump"

# Upload to S3
aws s3 cp "$BACKUP_DIR/${DB_NAME}_${DATE}.dump" \
  "s3://my-backups/${DB_NAME}/${DATE}.dump"

# Clean old backups
find "$BACKUP_DIR" -name "*.dump" -mtime +$RETENTION_DAYS -delete

echo "Backup completed: ${DB_NAME}_${DATE}.dump"
```

## Cron Schedule

```bash
# Daily at 2 AM
0 2 * * * /scripts/backup.sh >> /var/log/backup.log 2>&1
```

## Point-in-Time Recovery (PostgreSQL)

```bash
# Enable WAL archiving in postgresql.conf
wal_level = replica
archive_mode = on
archive_command = 'cp %p /archive/%f'

# Restore to specific time
pg_restore --target-time="2024-01-15 10:30:00"
```
