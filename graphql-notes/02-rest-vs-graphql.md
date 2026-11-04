# Step 2. REST vs GraphQL

## Why GraphQL was introduced

- Traditional REST APIs often return more data than needed (**over-fetching**) or less than needed (**under-fetching**).
- Clients sometimes need multiple requests to get related data.
- GraphQL was introduced by Facebook in 2012 to give clients more control over the data they fetch, with a single, flexible endpoint.

## REST vs GraphQL

| Aspect | REST | GraphQL |
| :--- | :--- | :--- |
| **Endpoints** | Multiple (e.g. `/users`, `/posts`) | Single (e.g. `/graphql`) |
| **Response shape** | Fixed (server decides) | Flexible (client decides) |
| **Over-fetching** | Common | Avoided |
| **Under-fetching** | Common (multiple requests) | Avoided (nested in one query) |
| **Versioning** | Often needed (`/v1/`, `/v2/`) | Usually not needed (schema evolves) |
| **Nested data** | Multiple API calls | Single query |

## How REST vs GraphQL works

```mermaid
flowchart TB
  subgraph REST["REST (multiple endpoints)"]
    C1[Client] -->|"GET /users/101"| U[User data]
    C1 -->|"GET /users/101/posts"| P[Posts data]
    C1 -->|"GET /users/101/comments"| Co[Comments data]
  end

  subgraph GQL["GraphQL (single endpoint)"]
    C2[Client] -->|"POST /graphql"| GS[GraphQL Server]
    GS --> UD[User + posts + comments in one response]
  end
```

- **REST:** Multiple requests to different endpoints to get related data.
- **GraphQL:** Single request to one endpoint for exactly the data needed.

## Over-fetching in REST

We only need user `id` and `name`, but REST returns much more.

**Request:** `GET /users/101`

```json
{
  "id": 101,
  "name": "Aman",
  "email": "aman@test.com",
  "phone": "9876543210",
  "address": "Bangalore",
  "createdAt": "2024-01-10",
  "isActive": true,
  "profilePic": "https://...",
  "bio": "Software Developer"
}
```

Fields from `email` onward are extra data we did not need (over-fetching).

## Under-fetching in REST

To get a user and their posts, we need multiple API calls.

**Call 1:** `GET /users/101`

```json
{ "id": 101, "name": "Aman" }
```

**Call 2:** `GET /users/101/posts`

```json
{
  "posts": [
    { "id": 1, "title": "GraphQL Basics" },
    { "id": 2, "title": "REST vs GraphQL" }
  ]
}
```

Multiple requests needed (under-fetching).

## GraphQL: fetch exactly what we need

**Request:** `POST /graphql`

```graphql
query GetUserWithPosts {
  user(id: "101") {
    id
    name
    posts {
      title
    }
  }
}
```

```json
{
  "data": {
    "user": {
      "id": "101",
      "name": "Aman",
      "posts": [
        { "title": "GraphQL Basics" },
        { "title": "REST vs GraphQL" }
      ]
    }
  }
}
```

## Key point

- GraphQL solves over-fetching and under-fetching problems of REST.
- Use a single endpoint and get exactly the data you need.
- Reduces the number of requests, improves performance, and gives more flexibility to clients.

---

[Index](index.md) | [← Prev](01-graphql-introduction.md) | [Next →](03-schema-types-and-sdl.md)
