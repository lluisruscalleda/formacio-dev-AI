# Step 1. Generate Data from Source Systems

Every pipeline starts where data is born: transactional databases, REST APIs, files, IoT sensors, or simulators for test environments. The goal is to produce structured events (often JSON) with a unique identifier, timestamp, and consistent business fields. In production, producers are application services; in training, a Python script or Kafka Connect Datagen generates realistic data to exercise the full flow.

```
Source Systems
+------------------+
| PostgreSQL (CDC) |
| REST API         |
| Mobile / IoT     |
| Datagen (dev)    |
+--------+---------+
         | JSON events
         v
    [Producer code]
```

## Code example

```python
# Python producer — synthetic orders
import json, time, uuid, random
from datetime import datetime, timezone

def make_order():
    return {
        "event_id": str(uuid.uuid4()),
        "event_type": "order_created",
        "event_time": datetime.now(timezone.utc).isoformat(),
        "customer_id": f"C{random.randint(1000, 9999)}",
        "amount": round(random.uniform(10, 500), 2),
        "currency": "EUR",
        "country": random.choice(["ES", "CAT-region", "FR"]),
    }

# En producció: crida API / CDC / JDBC en lloc de random
event = make_order()
print(json.dumps(event))
```

## Key points

- Define an event contract (schema) before sending anything to Kafka.
- Include event_id and timestamp for deduplication and ordering later.
- Separate environments (dev/staging/prod) with different topics or clusters.
- Simulate realistic volume and latency in load tests.

## Exam tip

On the exam, distinguish «operational source» (OLTP) from «analytic source» (already processed). Kafka ingests business events; it does not replace the DWH.

---

[Index](index.md) | [Next: Step 2 →](02-send-data-to-kafka.md)
