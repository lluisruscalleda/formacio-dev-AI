# Step 15. Subscriptions (Real-Time GraphQL)

Subscriptions allow the server to push data to clients in real time when something changes, instead of waiting for the client to request it.

## Why use subscriptions?

- Real-time updates
- Better user experience
- Ideal for events and live data
- Avoid constant polling

## What are subscriptions?

- Real-time server push of data to clients.
- Uses a **persistent connection** (usually WebSocket).
- Unlike queries or mutations, the server sends updates when data changes.
- Commonly used for chat, notifications, live dashboards, etc.

## How subscriptions work

```mermaid
flowchart LR
  Client["Client Web / Mobile"]
  Server["GraphQL Server\nSubscription + Pub/Sub"]
  Events["Event sources\nDB, app events, external"]
  Client -->|"Subscribe (WebSocket)"| Server
  Events -->|"Publish events"| Server
  Server -->|"Pushed updates (real-time)"| Client
```

## Schema example

```graphql
type Subscription {
  messageAdded(roomId: ID!): Message
}

type Message {
  id: ID!
  text: String!
  roomId: ID!
  user: User!
  createdAt: String!
}
```

## Client subscription example

```graphql
subscription OnMessageAdded($roomId: ID!) {
  messageAdded(roomId: $roomId) {
    id
    text
    roomId
    user {
      id
      name
    }
    createdAt
  }
}
```

```json
{
  "roomId": "room-123"
}
```

## Common use cases

- **Real-time chat** (new messages in a room)
- **Notifications** (alerts, system updates)
- **Live dashboards** (metrics, analytics)
- **Stock updates** (live price changes)
- **Sports scores** (real-time match updates)
- **Collaborative apps** (shared documents)

## Notes / best practices

- Authenticate the WebSocket connection.
- Use meaningful event/subscription names.
- Unsubscribe when the component or page is cleaned up.
- Avoid leaking events to unauthorized users.

## Quick takeaway

Subscriptions keep a live connection open and push updates when data changes.

---

[Index](index.md) | [← Prev](14-authentication-authorization-and-security.md) | [Next →](16-summary-and-production-architecture.md)
