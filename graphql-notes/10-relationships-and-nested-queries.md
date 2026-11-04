# Step 10. Relationships & Nested Queries

GraphQL simplifies working with related data through nested queries, allowing retrieval of connected objects (e.g. User → Posts → Comments) in a single request.

## What you'll learn

- How GraphQL handles relationships
- Nested queries and nested responses
- Resolver flow for related data
- One-to-one vs one-to-many relationships
- Real-world use cases

## Why relationships matter

- GraphQL models connected data naturally.
- Nested queries fetch related objects in one request.
- Useful for deeply nested cases like User → Posts → Comments.
- Reduces the need for multiple API calls to get related data.

## Schema example

```graphql
type User {
  id: ID!
  name: String!
  posts: [Post!]!
}

type Post {
  id: ID!
  title: String!
  content: String
  comments: [Comment!]!
}

type Comment {
  id: ID!
  text: String!
  user: User!
}
```

## Nested query example

```graphql
query GetUser {
  user(id: "101") {
    id
    name
    posts {
      title
      comments {
        text
      }
    }
  }
}
```

## JSON response

```json
{
  "data": {
    "user": {
      "id": "101",
      "name": "Aman",
      "posts": [
        {
          "title": "GraphQL Basics",
          "comments": [
            { "text": "Great post!" },
            { "text": "Very helpful!" }
          ]
        }
      ]
    }
  }
}
```

## Resolver chain

```mermaid
flowchart LR
  A[Client GraphQL query] --> B[Query.user resolver]
  B --> C[User object]
  C --> D[User.posts resolver]
  D --> E[Post objects]
  E --> F[Post.comments resolver]
  F --> G[Nested JSON response]
```

## One-to-one vs one-to-many

| Feature | One-to-one | One-to-many |
| :--- | :--- | :--- |
| **Relationship** | One record linked to one record | One record linked to many |
| **Example** | User → Profile/Avatar | User → Posts/Comments |
| **Schema field** | `profile: Profile` | `posts: [Post!]!` |
| **Use case** | User profile information | Blog posts, comments, orders, items |

## Practical use cases

- **Blog systems:** User → Posts → Comments
- **E-commerce:** Order → Items
- **Social media:** User → Posts → Comments (feeds, likes)

## Quick takeaway

GraphQL nested queries let clients fetch connected data in one structured response.

---

[Index](index.md) | [← Prev](09-resolvers.md) | [Next →](11-query-execution-n-plus-one-and-dataloader.md)
