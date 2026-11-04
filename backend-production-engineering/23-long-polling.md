# Step 23. Long Polling

Client requests data; server holds the connection open until new data exists or a timeout occurs.

## Why it matters

- Operators and backend engineers encounter **long polling** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Simpler than WebSockets through some proxies; higher overhead than SSE for one-way push.

## Tip

Set proxy/load-balancer idle timeouts above your long-poll duration.

---

[← Prev](22-websockets.md) | [Index](index.md) | [Next →](24-server-sent-events.md)
