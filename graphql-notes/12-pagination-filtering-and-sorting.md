# Step 12. Pagination, Filtering & Sorting

Pagination, filtering, and sorting help you fetch the right data from large datasets in a clean, efficient, and flexible way using GraphQL.

## Key benefits

- Fetch only required data
- Better performance
- Flexible and reusable queries
- Improved user experience

## Why pagination is needed

- Large result sets can be slow and hard to handle.
- Better performance by fetching small chunks.
- Faster loading for client applications.
- Lower database and server load.

## Offset pagination (page & limit)

```graphql
query GetPosts($page: Int, $limit: Int) {
  posts(page: $page, limit: $limit) {
    id
    title
    content
    createdAt
  }
}
```

```json
{
  "page": 2,
  "limit": 10
}
```

## Cursor-based pagination

```graphql
query GetPosts($first: Int, $after: String) {
  posts(first: $first, after: $after) {
    edges {
      cursor
      node {
        id
        title
        createdAt
      }
    }
    pageInfo {
      hasNextPage
      endCursor
    }
  }
}
```

## Filtering and sorting arguments

```graphql
query GetPosts(
  $status: String,
  $category: String,
  $sortBy: String,
  $order: String,
  $page: Int,
  $limit: Int
) {
  posts(
    status: $status,
    category: $category,
    sortBy: $sortBy,
    order: $order,
    page: $page,
    limit: $limit
  ) {
    id
    title
    status
    category
    createdAt
  }
}
```

```json
{
  "status": "PUBLISHED",
  "category": "TECH",
  "sortBy": "createdAt",
  "order": "DESC",
  "page": 1,
  "limit": 10
}
```

## Offset vs cursor pagination

| Feature | Offset pagination | Cursor pagination |
| :--- | :--- | :--- |
| **How it works** | Uses page and limit (offset) | Uses a cursor pointing to the last item |
| **Performance** | Slower for large datasets | Better (uses indexes) |
| **Duplicates / missing data** | Can duplicate or miss rows if data changes | More consistent |
| **Scalability** | Not ideal for very large datasets | Highly scalable |

## Flow: request → resolver → database → response

```mermaid
flowchart LR
  Client["Client query\npage/limit or first/after + filters"]
  Server["GraphQL server\nparse, filter, sort, paginate"]
  DB[(Database)]
  Resp["JSON response\nposts + pageInfo"]
  Client --> Server --> DB --> Resp
```

## Quick takeaway

Use offset for simple pagination and cursor pagination for large or dynamic datasets.

---

[Index](index.md) | [← Prev](11-query-execution-n-plus-one-and-dataloader.md) | [Next →](13-errors-and-nullability.md)
