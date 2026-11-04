# Step 8. Transform Data Using SQL

Register a temp view and express aggregations and joins declaratively with spark.sql or createOrReplaceTempView. SQL helps analysts and integrates with dbt on materialized tables.

## Code example

```python
enriched.createOrReplaceTempView("orders_clean")

daily_revenue = spark.sql("""
    SELECT
        date_trunc('day', event_ts) AS order_date,
        currency,
        COUNT(*) AS order_count,
        SUM(amount) AS total_amount
    FROM orders_clean
    GROUP BY 1, 2
""")
```

## Key points

- createOrReplaceTempView('orders_clean')
- Aggregations by time window (date_trunc, window).
- CTEs for readable pipelines.
- Gold layer = metrics ready for BI.

---

[← Step 7](07-apply-business-transformations.md) | [Index](index.md) | [Step 9 →](09-apply-data-quality-rules.md)
