# Step 3. Schema, Types & SDL

A GraphQL schema defines the structure of your API—what types of data are available and how they are related. We use GraphQL SDL (Schema Definition Language) to write schemas in a readable, declarative way.

## What is a schema?

- Defines the types and structure of the data.
- Specifies the entry points (Query, Mutation).
- Acts as a contract between client and server.
- Written using GraphQL SDL.
- Helps validate queries at compile time.

## GraphQL SDL basics

- SDL is a readable syntax to define the schema.
- We define types, fields, and their relationships.
- It does not contain any implementation logic.
- The server uses this schema to validate queries and execute them.

## Scalar types (built-in)

| Type | Description |
| :--- | :--- |
| **Int** | Whole numbers (e.g. 1, 42) |
| **Float** | Decimal numbers (e.g. 3.14) |
| **String** | Text values (e.g. `"Hello"`) |
| **Boolean** | True or false |
| **ID** | Unique identifier (usually a string) |

## Type notation

- **Non-null (`!`):** Field must have a value and cannot be null — e.g. `name: String!`
- **List (`[]`):** Array of values — e.g. `posts: [Post!]!` (non-null list of non-null `Post` objects)

## Object types example

```graphql
type User {
  id: ID!
  name: String!
  email: String!
  posts: [Post!]!
}

type Post {
  id: ID!
  title: String!
  content: String
  author: User!
}
```

```mermaid
flowchart LR
  User["User\nid, name, email, posts"] -->|"has many"| Post["Post\nid, title, content, author"]
```

## Root types

**Query (read data):**

```graphql
type Query {
  user(id: ID!): User
  users: [User!]!
  post(id: ID!): Post
  posts: [Post!]!
}
```

**Mutation (modify data):**

```graphql
type Mutation {
  createUser(name: String!, email: String!): User!
  createPost(title: String!, content: String!, authorId: ID!): Post!
}
```

## Complete schema (example)

```graphql
type User {
  id: ID!
  name: String!
  email: String!
  posts: [Post!]!
}

type Post {
  id: ID!
  title: String!
  content: String
  author: User!
}

type Query {
  user(id: ID!): User
  users: [User!]!
  post(id: ID!): Post
  posts: [Post!]!
}

type Mutation {
  createUser(name: String!, email: String!): User!
  createPost(title: String!, content: String!, authorId: ID!): Post!
}
```

## Key symbols summary

| Symbol / syntax | Meaning |
| :--- | :--- |
| `type Name { ... }` | Defines an object type |
| `fieldName: Type` | Field with a specific type |
| `!` | Non-null |
| `[Type]` | List of items |
| `[Type!]` | List of non-null items |
| `[Type!]!` | Non-null list of non-null items |

---

[Index](index.md) | [← Prev](02-rest-vs-graphql.md) | [Next →](04-queries-basic-to-nested.md)
