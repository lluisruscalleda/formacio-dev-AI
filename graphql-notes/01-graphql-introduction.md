# Step 1. GraphQL Introduction

GraphQL is a query language for APIs and a runtime for executing queries. It lets the client request exactly the data it needs.

## What is GraphQL?

- A query language for APIs and a runtime for executing queries.
- Clients request exactly the fields they need.
- Usually exposed through a single endpoint.
- Strongly typed schema helps define data and available operations.

## Why use GraphQL?

- Avoids over-fetching and under-fetching.
- Flexible response shape.
- Good for web and mobile apps.
- Fetch nested related data in one request.

## What is GraphQL good for?

- Modern web and mobile applications.
- Multiple clients (web, mobile, desktop).
- Complex and related data.
- Replacing multiple REST endpoints.

## Basic architecture

```mermaid
flowchart LR
  Client["Web / Mobile Client\n(Web, iOS, Android)"]
  Server["GraphQL Server\nSchema + Resolvers"]
  DB[(Database)]
  REST[REST API]
  MS[Microservice]

  Client -->|"GraphQL Query (HTTP POST)"| Server
  Server --> DB
  Server --> REST
  Server --> MS
  Server -->|"Final Response (JSON)"| Client
```

## Example query

```graphql
query GetUser {
  user(id: "101") {
    id
    name
    email
    posts {
      title
    }
  }
}
```

## Example response

```json
{
  "data": {
    "user": {
      "id": "101",
      "name": "Aman",
      "email": "aman@test.com",
      "posts": [
        {
          "title": "GraphQL Basics"
        }
      ]
    }
  }
}
```

## Key terms

| Term | Meaning |
| :--- | :--- |
| **Schema** | Defines the types and structure of the data. |
| **Query** | Operation to fetch data. |
| **Field** | A piece of data in a type. |
| **Resolver** | Function that fetches data for a field. |
| **Endpoint** | Usually a single URL (e.g. `/graphql`). |

## Key benefits

- **Exact data:** Client gets only what it requests.
- **Single endpoint:** All operations via one endpoint.
- **Typed schema:** Clear structure and better developer experience.
- **Nested fetching:** Fetch related data in one request.

## Quick takeaway

GraphQL lets the client ask for exactly the data it needs.

---

[Index](index.md) | [Next →](02-rest-vs-graphql.md)
