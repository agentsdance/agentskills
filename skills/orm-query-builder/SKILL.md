---
name: orm-query-builder
description: Build efficient database queries using ORMs. Use when the user needs to write Prisma, Sequelize, SQLAlchemy, or other ORM queries.
---

# ORM Query Builder

Construct efficient database queries with popular ORMs.

## Prisma (TypeScript)

```typescript
// Find with relations
const user = await prisma.user.findUnique({
  where: { id: 1 },
  include: {
    posts: {
      where: { published: true },
      orderBy: { createdAt: 'desc' },
      take: 10,
    },
    profile: true,
  },
});

// Complex filtering
const users = await prisma.user.findMany({
  where: {
    OR: [
      { email: { contains: 'example.com' } },
      { name: { startsWith: 'John' } },
    ],
    posts: { some: { published: true } },
  },
});

// Aggregations
const stats = await prisma.post.aggregate({
  _count: { id: true },
  _avg: { views: true },
  where: { published: true },
});

// Transactions
const [user, post] = await prisma.$transaction([
  prisma.user.create({ data: userData }),
  prisma.post.create({ data: postData }),
]);
```

## SQLAlchemy (Python)

```python
from sqlalchemy import select, and_, or_

# Basic query
stmt = select(User).where(User.email == "test@example.com")
user = session.execute(stmt).scalar_one_or_none()

# Join
stmt = (
    select(User, Post)
    .join(Post, User.id == Post.author_id)
    .where(Post.published == True)
)

# Complex filtering
stmt = select(User).where(
    or_(
        User.email.contains("example.com"),
        User.name.startswith("John")
    )
)

# Aggregation
from sqlalchemy import func
stmt = select(func.count(Post.id), func.avg(Post.views))
```

## Sequelize (JavaScript)

```javascript
// Find with associations
const user = await User.findByPk(1, {
  include: [{
    model: Post,
    where: { published: true },
    required: false,
  }],
});

// Complex where
const users = await User.findAll({
  where: {
    [Op.or]: [
      { email: { [Op.like]: '%example.com' } },
      { name: { [Op.startsWith]: 'John' } },
    ],
  },
});
```

## Performance Tips

| Tip | Description |
|-----|-------------|
| Select fields | Only fetch needed columns |
| Eager loading | Avoid N+1 with includes |
| Pagination | Use limit/offset or cursors |
| Indexes | Add DB indexes for filters |
