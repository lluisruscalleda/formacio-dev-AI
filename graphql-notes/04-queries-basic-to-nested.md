# Step 4. Queries — Basic to Nested

In GraphQL, a query is used to fetch (read) data from the server. You can request exactly the fields you need, and even fetch related (nested) data in a single query.

## When to use queries?

- Fetch data from the server (read operations).
- Get a single resource or multiple resources.
- Fetch related / nested data in one request.
- Request only the fields you need.

## What is a query?

- A query is a read operation to fetch data.
- You specify the fields you want.
- The response contains only the requested fields.
- You can also fetch related (nested) data in the same query.

## Basic query — fetch a user by ID

```graphql
query GetUser {
  user(id: "101") {
    id
    name
    email
  }
}
```

```json
{
  "data": {
    "user": {
      "id": "101",
      "name": "Aman",
      "email": "aman@test.com"
    }
  }
}
```

## Nested query — fetch user and posts

```graphql
query GetUserWithPosts {
  user(id: "101") {
    id
    name
    email
    posts {
      id
      title
    }
  }
}
```

## Response shape mirrors the query shape

- The structure of the response exactly matches the structure of the query.
- If you request nested fields (like `posts`), the response will also be nested the same way.
- Only the fields you ask for are returned.

```mermaid
flowchart TB
  Q["Query shape\nuser → id, name, posts → id, title"]
  R["Response shape\nuser → id, name, posts → id, title"]
  Q <-->|same shape| R
```

## JSON response — nested query

```json
{
  "data": {
    "user": {
      "id": "101",
      "name": "Aman",
      "email": "aman@test.com",
      "posts": [
        { "id": "1", "title": "GraphQL Basics" },
        { "id": "2", "title": "Building APIs" }
      ]
    }
  }
}
```

## Query flow

```mermaid
flowchart LR
  Client["Client\n(Web / Mobile)"]
  Server["GraphQL Server\nSchema + Resolvers"]
  Client -->|"GraphQL Query (HTTP POST)"| Server
  Server -->|"Response (JSON)"| Client
```

## Practical notes

- Request only the fields you need (avoid over-fetching).
- Use nested queries to get related data in one request.
- The response shape always mirrors the query shape.
- You can give a name to your query (e.g. `GetUserWithPosts`).
- Queries are read-only and do not modify data.

---

[Index](index.md) | [← Prev](03-schema-types-and-sdl.md) | [Next →](05-arguments-variables-and-operation-names.md)
