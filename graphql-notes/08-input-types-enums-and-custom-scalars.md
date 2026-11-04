# Step 8. Input Types, Enums & Custom Scalars

Input types, enums, and custom scalars help us define structured, type-safe, and reusable data for GraphQL operations. They make our API cleaner, easier to use, and help with validation.

## What we will learn

- Why input types are used
- Input type example (`CreateUserInput`)
- Enum example (`Role`)
- Mutation using input type and enum
- Custom scalars (e.g. `DateTime`)
- Schema and variables examples

## Why use input types?

- Send multiple fields as a single argument to a mutation or query.
- Keep operations clean and organized.
- Enables input validation.
- Makes the API easier to maintain and extend.

## Input type example

```graphql
input CreateUserInput {
  name: String!
  email: String!
  role: Role!
  joinedAt: DateTime
}
```

## Enum example

```graphql
enum Role {
  ADMIN
  USER
}
```

## Mutation using input type and enum

```graphql
mutation CreateUser($input: CreateUserInput!) {
  createUser(input: $input) {
    id
    name
    email
    role
    joinedAt
  }
}
```

## How custom scalars work

- Custom scalars allow data types that are not available by default in GraphQL.
- **Examples:** `DateTime`, `URL`, `Email`, `JSON`, etc.
- `DateTime` commonly represents date and time in a standard format (e.g. ISO 8601).
- The server defines how to parse, validate, and serialize the custom scalar.

```graphql
# Custom scalar for date and time
scalar DateTime
```

## Flow: input object → mutation → response

```mermaid
flowchart LR
  In["Input object (variables)\nname, email, role"]
  Mut["Mutation createUser"]
  Out["Response JSON\nid, name, email, role, joinedAt"]
  In --> Mut --> Out
```

**Variables (JSON):**

```json
{
  "input": {
    "name": "Aman",
    "email": "aman@test.com",
    "role": "ADMIN",
    "joinedAt": "2024-05-10T10:00:00Z"
  }
}
```

**Response:**

```json
{
  "id": "101",
  "name": "Aman",
  "email": "aman@test.com",
  "role": "ADMIN",
  "joinedAt": "2024-05-10T10:00:00Z"
}
```

## Key takeaway

- Input types keep mutations and queries clean and organized.
- Enums restrict values to a predefined set (e.g. `ADMIN`, `USER`).
- Custom scalars like `DateTime` handle specialized data types.
- They improve validation and reduce errors.
- Result in a cleaner, more maintainable, type-safe GraphQL API.

---

[Index](index.md) | [← Prev](07-mutations-create-update-delete.md) | [Next →](09-resolvers.md)
