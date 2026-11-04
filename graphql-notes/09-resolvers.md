# Step 9. Resolvers

## What is a resolver?

- A resolver returns data for a field in the schema.
- Each field can have its own resolver function.
- Can fetch data from database, external API, or other services.
- Gives control over how and where data is fetched for each field.

## Resolver function signature

A resolver function has four parameters.

| Parameter | Description |
| :--- | :--- |
| **parent** | Result from the parent field (`undefined` for root Query). |
| **args** | Arguments passed to the field. |
| **context** | Shared resources (e.g. database, auth). |
| **info** | Information about the query execution (field details, selection set). |

**Signature:** `(parent, args, context, info) => { ... }`

## Example schema + resolvers (JavaScript)

**Schema:**

```graphql
type Query {
  user(id: ID!): User
}

type User {
  id: ID!
  name: String
  email: String
  posts: [Post]
}

type Post {
  id: ID!
  title: String
}
```

**Resolvers:**

```javascript
const resolvers = {
  Query: {
    user: async (_, { id }, context) => {
      return context.db.users.findById(id);
    }
  },
  User: {
    posts: async (parent, args, context) => {
      return context.db.posts.findByUserId(parent.id);
    }
  }
};
```

## Execution flow

```mermaid
flowchart LR
  Client[Client Web/Mobile]
  Server["GraphQL Server\nSchema + Resolvers"]
  DB[(Database)]
  API[External API]
  Svc[Microservice]
  Client -->|GraphQL Query| Server
  Server --> DB
  Server --> API
  Server --> Svc
  Server -->|JSON response| Client
```

## Best practices

- Keep resolvers thin (only fetch and return data).
- Move heavy business logic to a service layer.
- Use **context** for authentication and shared resources (e.g. database connections).
- Avoid **N+1 query problem** using **DataLoader**.

## Example response

```json
{
  "data": {
    "user": {
      "id": "101",
      "name": "Aman",
      "email": "aman@test.com",
      "posts": [
        { "id": "1", "title": "GraphQL Basics" },
        { "id": "2", "title": "Resolvers in GraphQL" }
      ]
    }
  }
}
```

## Quick takeaway

Resolvers return data for each field and connect your schema to real data sources.

---

[Index](index.md) | [← Prev](08-input-types-enums-and-custom-scalars.md) | [Next →](10-relationships-and-nested-queries.md)
