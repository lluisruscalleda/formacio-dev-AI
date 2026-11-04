# Step 99. HTTP/2 & HTTP/3

Multiplexed HTTP versions reducing head-of-line blocking; HTTP/3 uses QUIC over UDP.

## Why it matters

- Operators and backend engineers encounter **http/2 & http/3** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Enable HTTP/2+TLS at edge; terminate and proxy to upstreams as supported.

## Tip

Server push is rarely needed—prefer preload hints.

---

[← Prev](98-tcp-vs-udp.md) | [Index](index.md) | [Next →](100-grpc.md)
