# Step 3. Spark SQL & structured data processing

## What is Spark SQL?

- Spark module for **structured** and semi-structured data.
- **DataFrame** abstraction plus **SQL** over tables.
- Connectors: Parquet, JSON, CSV, Hive, JDBC, and more.
- **Catalyst optimizer** compiles queries into efficient physical plans.

## Position in the Spark ecosystem

```mermaid
flowchart TB
  SQL[SQL queries]
  DF[DataFrame API]
  DS[Dataset API]
  SS[Structured Streaming]
  SQL --> CORE[Spark SQL]
  DF --> CORE
  DS --> CORE
  SS --> CORE
  CORE --> SC[Spark Core\nRDD, scheduling, memory]
```

## DataFrame vs Dataset vs RDD

| Feature | RDD | DataFrame | Dataset |
|---------|-----|-----------|---------|
| Data type | Any objects | Structured columns | Typed rows |
| Schema | No | Yes | Yes |
| API level | Low | High | High |
| Type safety | No | No | Yes (Scala/Java) |
| Languages | Java, Scala, Python, R | All | Java, Scala |
| Performance | Lower | Higher | Higher |

## Reading and writing data

```scala
val df = spark.read
  .option("header", "true")
  .option("inferSchema", "true")
  .csv("/data/customers.csv")

df.write
  .mode("overwrite")
  .parquet("/output/customers")
```

Example CSV rows: `id,name,age` → `1,Alice,25`, `2,Bob,28`, `3,Carol,30`.

## Spark SQL query

```scala
df.createOrReplaceTempView("customers")

val result = spark.sql("""
  SELECT name, COUNT(*) AS cnt
  FROM customers
  WHERE age > 25
  GROUP BY name
""")
result.show()
```

| name | cnt |
|------|-----|
| Bob | 1 |
| Carol | 1 |

## DataFrame operations

```scala
df.select("name", "age").show()
df.filter("age > 25").show()
df.groupBy("name").count().show()
df.orderBy("age").show()
df.withColumn("age_group",
  when(col("age") > 25, "Senior").otherwise("Junior")).show()
```

## Catalyst optimizer

- Converts **logical plan → analyzed plan → optimized plan → physical plan**.
- Applies **filter pushdown**, **column pruning**, and **predicate pushdown**.

```mermaid
flowchart LR
  Q[SQL / DataFrame] --> L[Logical plan]
  L --> A[Analyzed plan]
  A --> O[Optimized plan\nCatalyst]
  O --> P[Physical plan]
  P --> X[Execute on cluster]
```

## Takeaway

Use **Spark SQL** when schema, SQL, and optimizer-driven execution matter more than hand-tuned RDD logic.

---

[← Prev](02-apache-spark-advanced-concepts.md) | [Index](index.md) | [Next →](04-apache-kafka-big-data-streaming.md)
