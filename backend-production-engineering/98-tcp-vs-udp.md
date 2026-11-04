# Step 98. TCP vs UDP

TCP gives reliable ordered delivery; UDP is lightweight and datagram-based for loss-tolerant realtime media.

## Why it matters

- Operators and backend engineers encounter **tcp vs udp** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

HTTP/3 runs over QUIC (UDP) with built-in encryption and migration.

## Tip

Choose UDP only when you handle loss/reorder in application logic.

---

[← Prev](97-dns.md) | [Index](index.md) | [Next →](99-http2-and-http3.md)
