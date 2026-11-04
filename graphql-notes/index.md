# GraphQL Notes — 16 steps

Formacio study document · Carousel: **GraphQL Notes**
This topic walks from GraphQL fundamentals through schema SDL, queries, mutations, resolvers, relationships, performance (N+1 and DataLoader), pagination, errors, security, subscriptions, and production architecture. Slide text is in English; steps link in order with no image assets.

## Learning path

```mermaid
flowchart LR
  S1[1 Intro] --> S2[2 REST vs GQL]
  S2 --> S3[3 Schema SDL]
  S3 --> S4[4 Queries]
  S4 --> S5[5 Variables]
  S5 --> S6[6 Fragments]
  S6 --> S7[7 Mutations]
  S7 --> S8[8 Input types]
  S8 --> S9[9 Resolvers]
  S9 --> S10[10 Relationships]
  S10 --> S11[11 N+1]
  S11 --> S12[12 Pagination]
  S12 --> S13[13 Errors]
  S13 --> S14[14 Security]
  S14 --> S15[15 Subscriptions]
  S15 --> S16[16 Production]
```

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [GraphQL Introduction](01-graphql-introduction.md) | What GraphQL is, architecture, example query/response, key terms and benefits. |
| 2 | [REST vs GraphQL](02-rest-vs-graphql.md) | Over/under-fetching, comparison table, REST vs single-endpoint flow. |
| 3 | [Schema, Types & SDL](03-schema-types-and-sdl.md) | Scalars, null/list notation, object types, Query/Mutation roots, symbol summary. |
| 4 | [Queries — Basic to Nested](04-queries-basic-to-nested.md) | Read operations, nested fields, response shape mirrors query, query flow. |
| 5 | [Arguments, Variables & Operation Names](05-arguments-variables-and-operation-names.md) | Field args, `$` variables, required defaults, operation naming, HTTP flow. |
| 6 | [Aliases, Fragments & Directives](06-aliases-fragments-and-directives.md) | Aliases, fragments, inline fragments, `@include` / `@skip`. |
| 7 | [Mutations — Create, Update & Delete](07-mutations-create-update-delete.md) | create/update/delete mutations, responses, mutation flow, tips. |
| 8 | [Input Types, Enums & Custom Scalars](08-input-types-enums-and-custom-scalars.md) | `CreateUserInput`, `Role` enum, `DateTime` scalar, variables JSON. |
| 9 | [Resolvers](09-resolvers.md) | Resolver signature, JavaScript example, execution flow, best practices. |
| 10 | [Relationships & Nested Queries](10-relationships-and-nested-queries.md) | User/Post/Comment schema, resolver chain, one-to-one vs one-to-many. |
| 11 | [Query Execution, N+1 & DataLoader](11-query-execution-n-plus-one-and-dataloader.md) | Execution steps, N+1 problem, bad vs DataLoader resolvers, comparison table. |
| 12 | [Pagination, Filtering & Sorting](12-pagination-filtering-and-sorting.md) | Offset vs cursor pagination, filter/sort args, request flow. |
| 13 | [Errors & Nullability](13-errors-and-nullability.md) | `data` + `errors`, null bubbling, common error codes, practices. |
| 14 | [Authentication, Authorization & Security](14-authentication-authorization-and-security.md) | JWT flow, auth vs authz, resolver checks, security checklist, risks. |
| 15 | [Subscriptions (Real-Time GraphQL)](15-subscriptions-real-time-graphql.md) | WebSocket pub/sub, schema and client subscription, use cases. |
| 16 | [Summary & Production Architecture](16-summary-and-production-architecture.md) | Production diagram, request flow, performance, security, revision table. |
