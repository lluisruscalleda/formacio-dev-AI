# Step 6. Apache Flink — stream processing architecture

## What is Apache Flink?

- Distributed **stream-first** engine; also runs batch as bounded streams.
- **Low latency**, high throughput, **fault tolerance**.
- **Event-time** semantics and **stateful** computation.
- Used for real-time analytics, fraud detection, monitoring, and complex event processing.

## Flink architecture (high level)

```mermaid
flowchart TB
  CL[Client\nFlink program] -->|Submit job| JM[JobManager]
  JM -->|Schedule tasks| TM1[TaskManager]
  JM --> TM2[TaskManager]
  TM1 <-->|Data + state| TM2
```

| Role | Responsibility |
|------|----------------|
| **Client** | Builds job (DataStream / Table API) and submits |
| **JobManager** | Scheduling, resources, checkpoints, recovery |
| **TaskManager** | Executes tasks, manages memory and local state |

## Key components

| Component | Description |
|-----------|-------------|
| **JobManager** | Master; coordinates execution and checkpoints |
| **TaskManager** | Worker; runs subtasks in **slots** (CPU + memory) |
| **State backend** | In-memory or disk-backed state |
| **Checkpoint** | Automatic periodic state snapshot |
| **Savepoint** | Manual snapshot for upgrades or migration |

## DataStream API flow

```mermaid
flowchart LR
  SRC[Source\nKafka files socket] --> TX[Transformations\nmap filter keyBy window]
  TX --> RES[Result stream]
  RES --> SNK[Sink\nKafka DB files]
```

## Event time vs processing time

| Feature | Event time | Processing time |
|---------|------------|-----------------|
| Definition | Timestamp from the source event | Timestamp when Flink processes |
| Accuracy | Handles skew and reordering | Can misrepresent reality |
| Late events | Watermarks and allowed lateness | Ignored |
| Use cases | Analytics, fraud | Simple metrics |

## Windowing in Flink

- **Tumbling** — fixed, non-overlapping windows
- **Sliding** — overlapping windows
- **Session** — gap-based dynamic windows

## State management

Flink keeps **operator state** across events:

| State type | Holds |
|------------|--------|
| **ValueState** | Single value |
| **ListState** | List of values |
| **MapState** | Key-value map |
| **ReducingState / AggregatingState** | Incremental aggregates |

## Checkpoints and fault tolerance

- Periodic **checkpoints** persist operator state and offsets.
- On failure, jobs restart from the latest checkpoint.
- With supported sources/sinks, Flink aims for **exactly-once** end-to-end semantics.

## Takeaway

Flink excels when you need **event-time windows, rich state, and strong fault tolerance** on continuous streams.

---

[← Prev](05-real-time-stream-processing.md) | [Index](index.md) | [Next →](07-data-warehouse-vs-data-lake-vs-lakehouse.md)
