# Step 46. Horizontal Scaling

Adds more machines or pods to handle load—requires stateless app tier or externalized session state.

## Why it matters

- Operators and backend engineers encounter **horizontal scaling** when scaling services, shipping safely, or responding to outages.
- Pair this topic with neighboring steps in the index for end-to-end context.

## Key point

Design for **shared-nothing** workers behind a load balancer.

## Tip

Move sessions and uploads to Redis/S3 before scaling out.

---

[← Prev](45-autoscaling.md) | [Index](index.md) | [Next →](47-vertical-scaling.md)
