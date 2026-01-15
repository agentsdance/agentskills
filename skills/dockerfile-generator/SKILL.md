---
name: dockerfile-generator
description: Generate optimized Dockerfiles for applications. Use when the user needs to containerize applications, create multi-stage builds, or optimize Docker images.
---

# Dockerfile Generator

Create efficient, secure Dockerfiles for any application.

## Multi-stage Build (Node.js)

```dockerfile
# Build stage
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production

# Production stage
FROM node:20-alpine
WORKDIR /app
RUN addgroup -g 1001 -S nodejs && \
    adduser -S nodejs -u 1001
COPY --from=builder /app/node_modules ./node_modules
COPY --chown=nodejs:nodejs . .
USER nodejs
EXPOSE 3000
CMD ["node", "server.js"]
```

## Python Application

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies first (cache layer)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Run as non-root
RUN useradd -m appuser
USER appuser

EXPOSE 8000
CMD ["gunicorn", "-b", "0.0.0.0:8000", "app:app"]
```

## Go Application

```dockerfile
# Build stage
FROM golang:1.21-alpine AS builder
WORKDIR /app
COPY go.* ./
RUN go mod download
COPY . .
RUN CGO_ENABLED=0 go build -o /app/server

# Final stage
FROM scratch
COPY --from=builder /app/server /server
COPY --from=builder /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/
EXPOSE 8080
ENTRYPOINT ["/server"]
```

## Best Practices

| Practice | Benefit |
|----------|---------|
| Multi-stage builds | Smaller final images |
| .dockerignore | Exclude unnecessary files |
| Non-root user | Security |
| Layer caching | Faster builds |
| Specific tags | Reproducibility |
| HEALTHCHECK | Container monitoring |

## .dockerignore

```
node_modules
.git
.env
*.log
Dockerfile
docker-compose.yml
.dockerignore
```
