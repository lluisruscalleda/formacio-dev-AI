# Appendix: full JSON example

```json
{
  "event_id": "550e8400-e29b-41d4-a716-446655440000",
  "event_type": "order_created",
  "event_time": "2026-11-03T14:30:00Z",
  "customer_id": "C1042",
  "amount": 249.99,
  "currency": "EUR",
  "country": "ES",
  "items": [
    {"sku": "SKU-01", "qty": 2, "unit_price": 99.995}
  ]
}
```

Use this payload to practice `from_json` with a nested `StructType` (items array) and DQ rules on `amount > 0`.

[← Back to Index](index.md)
