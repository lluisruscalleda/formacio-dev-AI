# Step 6. Aliases, Fragments & Directives

Aliases, fragments, and directives help make GraphQL queries more flexible, reusable, and dynamic.

## What we'll learn

- Aliases to rename fields
- Fragments to reuse field selections
- Inline fragments for type-specific fields
- Directives (`@include`, `@skip`) for conditional fields

## Aliases (rename fields)

An alias lets you give a different name to a field in the response. Useful when calling the same field multiple times with different arguments.

```graphql
query {
  user1: user(id: "101") {
    id
    name
  }
  user2: user(id: "102") {
    id
    name
  }
}
```

## Fragments (reusable field selections)

Fragments let you define a set of fields once and reuse them in multiple places.

```graphql
fragment UserFields on User {
  id
  name
  email
}

query {
  user(id: "101") {
    ...UserFields
  }
}
```

## Inline fragments

Inline fragments let you query fields on a specific type within an interface or union.

```graphql
query {
  search(text: "GraphQL") {
    ... on User {
      id
      name
      email
    }
    ... on Post {
      id
      title
    }
  }
}
```

## Directives (`@include`, `@skip`)

Directives let you conditionally include or skip fields based on variables.

- `@include` → Include the field if the condition is true.
- `@skip` → Skip the field if the condition is true.

```graphql
query GetUser($withEmail: Boolean!, $skipName: Boolean!) {
  user(id: "101") {
    id
    name @skip(if: $skipName)
    email @include(if: $withEmail)
  }
}
```

## Feature summary

| Feature | Use |
| :--- | :--- |
| **Alias** | Rename a field in the response (multiple calls to the same field). |
| **Fragment** | Reuse a set of fields across multiple queries. |
| **Inline fragment** | Query fields on a specific type (interface/union). |
| **@include** | Include a field based on a condition. |
| **@skip** | Skip a field based on a condition. |

## How fragments reduce repetition

**Without fragment (repeated fields):**

```graphql
query {
  user(id: "101") {
    id
    name
    email
  }
  user(id: "102") {
    id
    name
    email
  }
}
```

**With fragment (reused fields):**

```graphql
fragment UserFields on User {
  id
  name
  email
}

query {
  user(id: "101") { ...UserFields }
  user(id: "102") { ...UserFields }
}
```

## Quick takeaway

Aliases give flexibility, fragments reduce repetition, inline fragments handle type-specific fields, and directives make queries dynamic.

---

[Index](index.md) | [← Prev](05-arguments-variables-and-operation-names.md) | [Next →](07-mutations-create-update-delete.md)
