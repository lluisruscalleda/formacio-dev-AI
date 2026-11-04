# Step 11. Query Execution, N+1 Problem & DataLoader

GraphQL executes a query by parsing, validating, and resolving fields. The N+1 problem happens when nested resolvers trigger too many database queries, which can be solved using DataLoader.

## Key point

- GraphQL resolves fields one by one.
- N+1 problem causes many database queries.
- DataLoader batches and caches requests.
- Use batching, caching, and query limits for better performance.

## How GraphQL executes a query

1. **Parse the query:** Convert query string into an AST (Abstract Syntax Tree).
2. **Validate against schema:** Check if the query is valid.
3. **Resolve root fields:** Call resolvers for top-level fields (e.g. `users`).
4. **Resolve nested fields:** Call resolvers for nested fields (e.g. `posts` for each user).
5. **Build JSON response:** Combine all resolved data into a single JSON response.

## N+1 problem

The N+1 problem happens when a resolver fetches related data for each item in a list, resulting in many database queries.

**Example:** Fetch 10 users, then 10 separate queries for their posts = 11 database calls (1 + 10).

```mermaid
flowchart TB
  Q["Query: users { id name posts { id title } }"]
  Q --> U["1 query: fetch 10 users"]
  Q --> P1["Query posts for user 1"]
  Q --> P2["Query posts for user 2"]
  Q --> P10["... user 10"]
  U --> Total["Total: 11 DB queries"]
  P1 --> Total
  P2 --> Total
  P10 --> Total
```

## Bad resolver pattern (causes N+1)

```javascript
const resolvers = {
  Query: {
    users: () => db.users.findAll() // 1 query
  },
  User: {
    posts: (user) =>
      db.posts.findByUserId(user.id) // called once per user
  }
};

// If there are 10 users, the posts resolver is called 10 times
// resulting in 10 additional queries (N queries).
```

## How DataLoader helps

- DataLoader batches multiple requests for the same data and caches the result within a single request.
- Instead of one query per user, it collects all user IDs and fetches posts in a single batched query.

```mermaid
flowchart LR
  IDs["User IDs 1..10"] --> DL["DataLoader batch + cache"]
  DL --> Q["Single DB query\nWHERE user_id IN (...)"]
  Q --> R["Grouped results per user"]
```

## Batching example with DataLoader

```javascript
const DataLoader = require('dataloader');

const postLoader = new DataLoader(async (userIds) => {
  const posts = await db.posts.find({
    where: { userId: { in: userIds } }
  });
  const grouped = new Map();
  userIds.forEach(id => grouped.set(id, []));
  posts.forEach(post => {
    grouped.get(post.userId).push(post);
  });
  return userIds.map(id => grouped.get(id) || []);
});

const resolvers = {
  User: {
    posts: (user, args, context) =>
      context.postLoader.load(user.id)
  }
};
```

## Without vs with DataLoader

| Aspect | Without DataLoader | With DataLoader |
| :--- | :--- | :--- |
| **DB calls** | N + 1 (1 for users + N for posts) | 2 (1 for users + 1 batched for posts) |
| **Performance** | Slower (many round trips) | Faster (batched) |
| **Duplicate fetching** | May fetch some data multiple times | Caches results per request |
| **Complexity** | Simple but inefficient | Slightly more setup, much more efficient |

## Best practices

- Batch database calls using DataLoader (or similar tool).
- Cache results per request to avoid duplicate fetching.
- Avoid expensive logic in nested resolvers.
- Monitor and limit query complexity to prevent performance issues.

## Quick takeaway

The N+1 problem happens when nested fields trigger repeated data fetching; DataLoader batches and caches those calls.

---

[Index](index.md) | [← Prev](10-relationships-and-nested-queries.md) | [Next →](12-pagination-filtering-and-sorting.md)
