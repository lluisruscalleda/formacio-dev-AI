# Step 11. Orchestrate with Airflow

Airflow coordinates batch tasks and micro-batches: check Kafka, launch spark-submit, run dbt, quality gates, and notifications. A DAG defines dependencies; it does not replace the streaming engine but supervises health and schedules.

## Code example

```python
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

with DAG(
    "kafka_orders_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule_interval="*/10 * * * *",
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
) as dag:
    check_kafka = PythonOperator(task_id="check_kafka", python_callable=verify_brokers)
    run_spark = PythonOperator(task_id="run_spark_job", python_callable=submit_streaming)
    run_dbt = PythonOperator(task_id="run_dbt", python_callable=trigger_dbt)
    check_kafka >> run_spark >> run_dbt
```

## Key points

- PythonOperator / SparkSubmitOperator / BashOperator.
- Sensors for Kafka lag before processing.
- Retries with backoff and Slack/email alerts.
- Idempotent tasks for safe reruns.

---

[← Step 10](10-load-to-data-warehouse.md) | [Index](index.md) | [Step 12 →](12-monitor-failures.md)
