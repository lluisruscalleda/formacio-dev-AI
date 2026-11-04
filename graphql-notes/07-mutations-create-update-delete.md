# Step 7. Mutations — Create, Update & Delete

Mutations in GraphQL are used to modify data on the server. They let the client **create**, **update**, or **delete** resources and usually return the updated data.

## When to use mutations?

- Create new records (e.g. `createUser`)
- Update existing records (e.g. `updateUser`)
- Delete records (e.g. `deleteUser`)
- Return the modified/updated data after the operation

## What is a mutation?

- A mutation is an operation to change data on the server (create, update, delete).
- It is defined inside the **Mutation** type.
- Similar to queries, it has a schema, resolver, and returns data (not just a success message).

## createUser mutation (create)

```graphql
mutation CreateUser {
  createUser(input: {
    name: "Aman",
    email: "aman@test.com"
  }) {
    id
    name
    email
  }
}
```

## updateUser mutation (update)

```graphql
mutation UpdateUser {
  updateUser(id: "101", input: {
    name: "Aman Kumar"
  }) {
    id
    name
    email
  }
}
```

## deleteUser mutation (delete)

```graphql
mutation DeleteUser {
  deleteUser(id: "101") {
    id
    name
    email
  }
}
```

## Example response (after create/update/delete)

```json
{
  "data": {
    "createUser": {
      "id": "101",
      "name": "Aman",
      "email": "aman@test.com"
    }
  }
}
```

## Mutation flow

```mermaid
flowchart LR
  Client[Client Web/Mobile]
  Server["GraphQL Server\nSchema + Resolver"]
  DB[(Database)]
  Client -->|mutation| Server
  Server -->|Create / Update / Delete| DB
  Server -->|JSON response| Client
```

## Practical tips

- Always return the fields you need after a mutation (e.g. `id`, `name`, `email`).
- Return meaningful data instead of just a success boolean.
- **Validate** input on the server (required fields, unique email).
- Use proper **error handling** to return clear error messages.

---

[Index](index.md) | [← Prev](06-aliases-fragments-and-directives.md) | [Next →](08-input-types-enums-and-custom-scalars.md)
