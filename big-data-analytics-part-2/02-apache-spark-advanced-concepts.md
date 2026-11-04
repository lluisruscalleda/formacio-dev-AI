# Step 2. Apache Spark — advanced concepts

## What is Apache Spark?

- Fast **distributed** data processing engine for big data analytics.
- High-level APIs in **Java, Python, Scala, and R**.
- Supports **batch**, **real-time**, **ML**, and **graph** workloads.
- Faster than classic MapReduce through **in-memory** computation and optimized execution.

## Spark architecture

```mermaid
flowchart TB
  DP[Driver program\nSparkContext] --> CM[Cluster manager\nStandalone / YARN / K8s / Mesos]
  CM --> W1[Worker node]
  CM --> W2[Worker node]
  W1 --> E1[Executors + cache/memory]
  W2 --> E2[Executors + cache/memory]
```

## Core abstractions

| Abstraction | Description | Use case |
|-------------|-------------|----------|
| **RDD** | Resilient Distributed Dataset; immutable, low-level API | Fine-grained control, legacy pipelines |
| **DataFrame** | Distributed rows with named columns | Structured SQL-like processing |
| **Dataset** | Typed DataFrame (Scala/Java) | Type-safe structured processing |

## Transformations vs actions

| Type | Behavior | Examples |
|------|----------|----------|
| **Transformations** | Lazy; return new RDD/DataFrame | `map`, `filter`, `flatMap`, `select`, `groupBy` |
| **Actions** | Trigger execution; return results or write | `collect`, `count`, `show`, `save`, `foreach` |

## Lazy evaluation and DAG

- Spark builds a **logical plan (DAG)** of transformations without running until an **action** runs.
- The DAG splits into **stages** at **shuffle** boundaries; each stage runs **tasks** in parallel on executors.

```mermaid
flowchart LR
  T1[Transformations\nstage 1] --> SH[Shuffle]
  SH --> T2[Transformations\nstage 2]
  T2 --> ACT[Action triggers execution]
```

## Caching and persistence

Reuse hot datasets across actions with `cache()` or `persist()` and storage levels such as `MEMORY_ONLY` or `MEMORY_AND_DISK`.

```python
df = spark.read.parquet("data.parquet")
df.cache()
df.count()   # materializes cache
df.show()    # reads from cache
```

## Spark execution flow

1. User code → **logical plan (DAG)**
2. **Catalyst optimizer** (for SQL/DataFrame) refines the plan
3. **Physical plan** and **stages**
4. **Task scheduling** on executors
5. **Parallel execution** on the cluster

## Takeaway

Spark wins on speed when you understand **lazy transforms, shuffle boundaries, and caching** before you tune clusters.

---

[← Prev](01-big-data-analytics-part-2-overview.md) | [Index](index.md) | [Next →](03-spark-sql-and-structured-data.md)
