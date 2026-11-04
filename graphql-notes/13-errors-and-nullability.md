# Step 13. Errors & Nullability

GraphQL can return both **data** and **errors** in the same response, allowing partial data even when some fields fail.

## Why this matters

- Handles partial failures gracefully.
- Predictable error format.
- Better debugging and user experience.
- Works well with nullable fields.

## GraphQL response format: data + errors

- A GraphQL response is always a JSON object.
- It contains a `data` field (which may be partial) and an `errors` array (if errors occur).
- The HTTP status code is usually **200**, even when errors are present.
- Errors contain a `message`, `path`, and optional `extensions`.

```json
{
  "data": {
  },
  "errors": [
    {
      "message": "...",
      "path": ["field", "subfield"],
      "extensions": { "code": "..." }
    }
  ]
}
```

## Example error JSON

User not found:

```json
{
  "data": {
    "user": null
  },
  "errors": [
    {
      "message": "User with id 101 not found",
      "path": ["user"],
      "extensions": {
        "code": "NOT_FOUND"
      }
    }
  ]
}
```

## Nullability concept

- Fields are **nullable** by default.
- Use `!` to mark a field as **non-nullable**.
- Nullability affects how values are allowed and how errors propagate.

| Type | Meaning | Example value |
| :--- | :--- | :--- |
| `String` | Can be a string or null | `"Aman"` or `null` |
| `String!` | Cannot be null | `"Aman"` |
| `[Post]` | List or items can be null | `null`, `[post1, null]` |
| `[Post!]` | List can be null; items cannot | `[post1, post2]` |
| `[Post!]!` | List and items cannot be null | `[post1, post2]` |

## Null bubbling (error propagation)

If a **non-nullable** field throws an error, the `null` value bubbles up to its nearest nullable parent.

```graphql
query {
  user(id: "101") {
    id
    name
    email
  }
}
```

When `name` (defined as `String!`) throws an error, the entire `user` object becomes `null`:

```json
{
  "data": {
    "user": null
  },
  "errors": [
    {
      "message": "Failed to fetch name",
      "path": ["user", "name"],
      "extensions": { "code": "INTERNAL_ERROR" }
    }
  ]
}
```

## Common errors in GraphQL

| Error type | When it happens | Example `extensions.code` |
| :--- | :--- | :--- |
| **Validation error** | Invalid query (syntax, missing field) | `GRAPHQL_VALIDATION_FAILED` |
| **Authentication error** | User not authenticated or authorized | `UNAUTHENTICATED` |
| **Not found error** | Resource not found | `NOT_FOUND` |
| **Server error** | Unexpected server failure | `INTERNAL_ERROR` |

## Best practices

- Provide clear and meaningful error messages.
- Use `extensions.code` for machine-readable error handling.
- Do not leak sensitive internal details (like stack traces).
- Log full errors on the server for debugging.
- Design schema nullability carefully; make fields non-null only when truly required.

## Quick takeaway

Good GraphQL APIs handle errors clearly and use nullability rules to make responses predictable.

---

[Index](index.md) | [← Prev](12-pagination-filtering-and-sorting.md) | [Next →](14-authentication-authorization-and-security.md)
