# Step 7. Apply Business Transformations

Apply domain logic here: customer segments, amount tiers, fraud flags, enrichment with dimensions (join to product catalog), derived columns with when/otherwise or UDFs.

## Code example

```python
from pyspark.sql.functions import when, lit

enriched = cleaned.withColumn(
    "order_tier",
    when(col("amount") >= 300, lit("HIGH"))
    .when(col("amount") >= 100, lit("MEDIUM"))
    .otherwise(lit("LOW")),
).withColumn(
    "is_eu",
    col("currency").isin(["EUR", "ES", "CAT-region"]),
)
```

## Key points

- withColumn + when/otherwise preferred over Python UDFs (performance).
- Broadcast join for small reference tables.
- Split transformations into reusable .transform() functions.
- Document business assumptions (e.g. fixed FX rate vs API).

---

[← Step 6](06-clean-the-data.md) | [Index](index.md) | [Step 8 →](08-transform-data-using-sql.md)
