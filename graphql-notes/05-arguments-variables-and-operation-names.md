# Step 5. Arguments, Variables & Operation Names

Arguments, variables, and operation names help make GraphQL queries flexible, reusable, and easier to debug. They let you pass dynamic values and name your operations.

## What we'll learn

- Passing field arguments.
- Using variables instead of hardcoded values.
- Required variables using `!`.
- Operation names and their benefits.
- Default values for variables.

## Field arguments

Field arguments let you pass input values to a field to filter, find, or customize the data. They are defined in the schema for each field. Common examples include `id`, `limit`, `offset`, and `filter`. Each argument has a name and a type.

## Hardcoded argument example

```graphql
{
  user(id: "101") {
    id
    name
    email
  }
}
```

This passes a fixed value `"101"` to the `id` argument. It works but is not flexible for reuse.

## Query variables

Variables let you pass dynamic values to your query. Define variables (prefixed with `$`) and provide values separately.

```graphql
query GetUser($id: ID) {
  user(id: $id) {
    id
    name
    email
  }
}
```

```json
{
  "id": "101"
}
```

## Required variables (using `!`)

Use `!` to make a variable required. If the value is not provided, GraphQL returns an error.

```graphql
query GetUser($id: ID!) {
  user(id: $id) {
    id
    name
    email
  }
}
```

Here `$id` is required. A value must be provided in the variables JSON, or an error occurs.

## Operation names

Name a query, mutation, or subscription for debugging, logging, and monitoring—especially with multiple operations.

```graphql
query GetUserById($id: ID!) {
  user(id: $id) {
    id
    name
    email
  }
}
```

## Default values for variables

If no value is supplied in the JSON, the default is used. Useful for optional filters like `limit` or `offset`.

```graphql
query GetUsers($limit: Int = 10) {
  users(limit: $limit) {
    id
    name
    email
  }
}
```

If `$limit` is missing from the variables JSON, the default value `10` is used.

## How it works (query + variables → server)

```mermaid
flowchart LR
  Doc["Query document\nquery GetUser($id: ID!) { ... }"]
  Vars["Variables JSON\n{ \"id\": \"101\" }"]
  HTTP["GraphQL HTTP request"]
  Server["GraphQL Server\nvalidate + execute"]
  Resp["Response JSON\n{ \"data\": { ... } }"]

  Doc --> HTTP
  Vars --> HTTP
  HTTP --> Server --> Resp
```

## Best practices

- Use variables instead of hardcoding values for dynamic data.
- Use required variables (`!`) for mandatory inputs.
- Give meaningful operation names.
- Use default values for optional parameters.
- Keep variable names descriptive (e.g. `$userId`, `$limit`).

---

[Index](index.md) | [← Prev](04-queries-basic-to-nested.md) | [Next →](06-aliases-fragments-and-directives.md)
