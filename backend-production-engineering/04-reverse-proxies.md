# Step 4. Reverse Proxies

A server that terminates client connections and forwards requests to upstream apps—often adding TLS, compression, and routing.

## Why it matters

- Operators and backend engineers encounter **reverse proxies** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Nginx/Envoy in front of app servers centralizes TLS, routing, and rate limits.

## Tip

Terminate TLS at the proxy; use HTTP/2 between client and proxy, keep HTTP/1.1 or HTTP/2 to upstreams as needed.

---

[← Prev](03-load-balancing.md) | [Index](index.md) | [Next →](05-api-gateways.md)
