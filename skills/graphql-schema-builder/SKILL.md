---
name: graphql-schema-builder
description: Design and build GraphQL schemas and resolvers. Use when the user needs to create GraphQL APIs, define types, or implement queries and mutations.
---

# GraphQL Schema Builder

Design type-safe GraphQL schemas and operations.

## Schema Definition

```graphql
type User {
  id: ID!
  email: String!
  name: String
  posts: [Post!]!
  createdAt: DateTime!
}

type Post {
  id: ID!
  title: String!
  content: String
  author: User!
  published: Boolean!
}

type Query {
  user(id: ID!): User
  users(limit: Int, offset: Int): [User!]!
  post(id: ID!): Post
}

type Mutation {
  createUser(input: CreateUserInput!): User!
  updateUser(id: ID!, input: UpdateUserInput!): User
  deleteUser(id: ID!): Boolean!
}

input CreateUserInput {
  email: String!
  name: String
}

input UpdateUserInput {
  email: String
  name: String
}
```

## Resolver Structure

```typescript
const resolvers = {
  Query: {
    user: (_, { id }) => db.users.findById(id),
    users: (_, { limit, offset }) => db.users.findAll({ limit, offset }),
  },
  Mutation: {
    createUser: (_, { input }) => db.users.create(input),
    updateUser: (_, { id, input }) => db.users.update(id, input),
  },
  User: {
    posts: (user) => db.posts.findByUserId(user.id),
  },
};
```

## Best Practices

| Practice | Description |
|----------|-------------|
| Use Input types | Separate input from output types |
| Non-null wisely | Only use `!` when truly required |
| Pagination | Use cursor-based for large lists |
| Error handling | Use union types for errors |
| N+1 prevention | Use DataLoader for batching |

## DataLoader Example

```javascript
const userLoader = new DataLoader(async (ids) => {
  const users = await db.users.findByIds(ids);
  return ids.map(id => users.find(u => u.id === id));
});
```
