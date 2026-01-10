---
name: docker-compose-builder
description: Create Docker Compose configurations for multi-container applications. Use when the user needs to orchestrate multiple services, set up development environments, or configure container networking.
---

# Docker Compose Builder

Configure multi-container applications with Docker Compose.

## Full Stack Application

```yaml
version: '3.8'

services:
  app:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      - DATABASE_URL=postgres://user:pass@db:5432/myapp
      - REDIS_URL=redis://redis:6379
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started
    volumes:
      - .:/app
      - /app/node_modules
    restart: unless-stopped

  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
      POSTGRES_DB: myapp
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d myapp"]
      interval: 5s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data
    command: redis-server --appendonly yes

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./certs:/etc/nginx/certs:ro
    depends_on:
      - app

volumes:
  postgres_data:
  redis_data:
```

## Development Override

```yaml
# docker-compose.override.yml
version: '3.8'

services:
  app:
    build:
      target: development
    volumes:
      - .:/app
    environment:
      - DEBUG=true
    command: npm run dev
```

## Common Commands

```bash
docker compose up -d              # Start in background
docker compose down               # Stop and remove
docker compose logs -f app        # Follow logs
docker compose exec app sh        # Shell into container
docker compose build --no-cache   # Rebuild images
```

## Environment Variables

```yaml
services:
  app:
    env_file:
      - .env
    environment:
      - NODE_ENV=production
```
