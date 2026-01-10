---
name: architecture-documenter
description: Document software architecture and system design. Use when the user needs to create architecture diagrams, document system components, or explain technical decisions.
---

# Architecture Documenter

Document software architecture and system design decisions.

## Architecture Decision Record (ADR)

```markdown
# ADR 001: Use PostgreSQL for Primary Database

## Status
Accepted

## Context
We need to choose a database for our application that will handle
user data, transactions, and analytics queries.

## Decision
We will use PostgreSQL as our primary database.

## Consequences

### Positive
- ACID compliance ensures data integrity
- Rich feature set (JSON support, full-text search)
- Strong community and ecosystem
- Excellent performance for complex queries

### Negative
- Requires more operational expertise than managed NoSQL
- Horizontal scaling more complex than NoSQL alternatives

### Neutral
- Team has moderate PostgreSQL experience

## Alternatives Considered
- **MySQL**: Less feature-rich, similar scaling challenges
- **MongoDB**: Better scaling but eventual consistency concerns
- **DynamoDB**: Lock-in to AWS, less query flexibility
```

## System Context Diagram (C4 Model)

```markdown
## System Context

```
┌─────────────────────────────────────────────────────────────────┐
│                         Internet Users                          │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Our Application                            │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────┐  │
│  │   Web App    │  │  Mobile App  │  │      Admin Panel     │  │
│  └──────────────┘  └──────────────┘  └──────────────────────┘  │
│                           │                                     │
│                           ▼                                     │
│                    ┌──────────────┐                             │
│                    │   API Layer  │                             │
│                    └──────────────┘                             │
│                           │                                     │
│         ┌─────────────────┼─────────────────┐                   │
│         ▼                 ▼                 ▼                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │  PostgreSQL  │  │    Redis     │  │     S3       │          │
│  └──────────────┘  └──────────────┘  └──────────────┘          │
└─────────────────────────────────────────────────────────────────┘
                                │
                                ▼
               ┌────────────────────────────────┐
               │      External Services         │
               │  (Stripe, SendGrid, Auth0)     │
               └────────────────────────────────┘
```
```

## Component Documentation

```markdown
## API Service

### Purpose
Handles all client requests and business logic.

### Technology Stack
- Runtime: Node.js 20
- Framework: Express.js
- Language: TypeScript

### Key Responsibilities
- Request validation and authentication
- Business logic execution
- Database operations
- External service integration

### Dependencies
- PostgreSQL: Primary data store
- Redis: Session cache and rate limiting
- Auth0: Authentication provider

### API Endpoints
See [API Documentation](./api.md)

### Deployment
- Platform: AWS ECS
- Scaling: Auto-scaling 2-10 instances
- Health check: GET /health
```
