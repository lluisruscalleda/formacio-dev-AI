# Step 14. Authentication, Authorization & Security

- **Authentication** verifies **who** the user is.
- **Authorization** decides **what** the user can do.
- **Security** protects your GraphQL API from abuse and attacks.

## Why it's important

- Protects sensitive data.
- Prevents unauthorized access.
- Stops malicious queries and abuse.
- Keeps your API and users safe.

## Authentication flow in GraphQL

```mermaid
flowchart LR
  Client["Client\nBearer token / JWT"]
  MW["Middleware\nvalidate token"]
  Ctx["GraphQL context\ncontext.user"]
  Res["Resolver\nallow or deny"]
  Client --> MW --> Ctx --> Res
```

1. **Client** sends a GraphQL request with a Bearer token / JWT in the `Authorization` header.
2. **Middleware** validates the token and extracts user information.
3. **GraphQL context** passes the authenticated user (usually `context.user`) to all resolvers.
4. **Resolver** uses `context.user` to allow or deny access.

## Authentication vs authorization

| Feature | Authentication | Authorization |
| :--- | :--- | :--- |
| **Purpose** | Verify identity (who you are) | Check permissions (what you can do) |
| **When it happens** | Before/at resolver using middleware | Inside resolvers (or directives) |
| **Common methods** | JWT, OAuth, API keys | Roles, permissions, ownership |
| **Example** | Validate JWT and get user | Only ADMIN can access `adminData` |
| **Result** | Authenticated user (identity) | Allow or deny access to resources |

## Resolver authentication example (Node.js)

```javascript
const resolvers = {
  Query: {
    me: (parent, args, context) => {
      if (!context.user) {
        throw new Error("Not authenticated");
      }
      return context.user;
    },

    adminData: (parent, args, context) => {
      if (context.user.role !== "ADMIN") {
        throw new Error("Not authorized");
      }
      return getAdminData();
    }
  }
};
```

## Security checklist for GraphQL APIs

- Validate and sanitize all input (prevents injection attacks).
- Use rate limiting (prevents abuse and brute force).
- Use HTTPS (encrypts data in transit).
- Set query depth and complexity limits (avoids expensive DoS queries).
- Disable introspection in production (hides schema from unauthorized users).
- Use persisted queries (only predefined, safe queries).
- Implement field-level authorization (protect sensitive fields).

## Role-based access example

```javascript
const resolvers = {
  Query: {
    profile: (parent, args, context) => {
      return context.user;
    },
    adminPanel: (parent, args, context) => {
      if (!context.user) throw new Error("Not authenticated");
      if (context.user.role !== "ADMIN") {
        throw new Error("Admin access only");
      }
      return getAdminData();
    }
  }
};
```

- **Regular user** → can access `profile`
- **Admin user** → can access `adminPanel`

## Common risks in GraphQL

**Broken authentication**

- No authentication on sensitive queries.
- Weak or invalid tokens; missing expiration handling.
- Allowing tokens in query parameters.

**Data exposure**

- Exposing sensitive fields (email, password).
- Over-fetching; introspection enabled in production.
- Missing field-level authorization.

**Expensive queries**

- Deeply nested queries (DoS).
- Complex queries without limits; no rate limiting.
- Unrestricted heavy backend operations.

## Quick takeaway

Always authenticate the user, authorize each sensitive action, and protect your GraphQL API with security limits.

---

[Index](index.md) | [← Prev](13-errors-and-nullability.md) | [Next →](15-subscriptions-real-time-graphql.md)
