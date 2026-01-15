---
name: systemd-service-creator
description: Create systemd service files for Linux. Use when the user needs to run applications as system services, manage process lifecycles, or configure automatic restarts.
---

# Systemd Service Creator

Create and manage systemd services for Linux applications.

## Basic Service File

```ini
# /etc/systemd/system/myapp.service
[Unit]
Description=My Application
Documentation=https://github.com/myorg/myapp
After=network.target
Wants=network-online.target

[Service]
Type=simple
User=myapp
Group=myapp
WorkingDirectory=/opt/myapp
ExecStart=/opt/myapp/bin/server
Restart=always
RestartSec=5

# Environment
Environment=NODE_ENV=production
Environment=PORT=3000
EnvironmentFile=/opt/myapp/.env

# Security
NoNewPrivileges=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/opt/myapp/data

# Logging
StandardOutput=journal
StandardError=journal
SyslogIdentifier=myapp

[Install]
WantedBy=multi-user.target
```

## Node.js Service

```ini
[Unit]
Description=Node.js Application
After=network.target

[Service]
Type=simple
User=nodejs
WorkingDirectory=/var/www/myapp
ExecStart=/usr/bin/node server.js
Restart=on-failure
RestartSec=10

Environment=NODE_ENV=production
Environment=PORT=3000

[Install]
WantedBy=multi-user.target
```

## Go Service with Socket Activation

```ini
[Unit]
Description=Go API Server
After=network.target

[Service]
Type=notify
User=api
ExecStart=/usr/local/bin/api-server
WatchdogSec=30
Restart=on-failure

# Hardening
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
AmbientCapabilities=CAP_NET_BIND_SERVICE
PrivateTmp=true
ProtectSystem=full

[Install]
WantedBy=multi-user.target
```

## Management Commands

```bash
# Install service
sudo cp myapp.service /etc/systemd/system/
sudo systemctl daemon-reload

# Enable auto-start
sudo systemctl enable myapp

# Service operations
sudo systemctl start myapp
sudo systemctl stop myapp
sudo systemctl restart myapp
sudo systemctl status myapp

# View logs
journalctl -u myapp -f
journalctl -u myapp --since "1 hour ago"
```

## Timer (Scheduled Tasks)

```ini
# /etc/systemd/system/backup.timer
[Unit]
Description=Daily Backup Timer

[Timer]
OnCalendar=*-*-* 02:00:00
Persistent=true

[Install]
WantedBy=timers.target
```
