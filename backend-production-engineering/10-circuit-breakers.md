# Step 10. Circuit Breakers

Stops calling a failing dependency after a threshold, giving it time to recover and protecting your own latency and threads.

## Why it matters

- Operators and backend engineers encounter **circuit breakers** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

```mermaid
stateDiagram-v2
  [*] --> Closed
  Closed --> Open: failure threshold
  Open --> HalfOpen: after cooldown
  HalfOpen --> Closed: probe succeeds
  HalfOpen --> Open: probe fails
```

## Key point

Open the circuit on sustained errors; half-open with probe requests before fully closing.

## Tip

Pair breakers with timeouts—without a timeout, threads still block.

---

[← Prev](09-service-discovery.md) | [Index](index.md) | [Next →](11-timeouts.md)
