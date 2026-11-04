# Step 14. Security and Governance

TLS encryption between clients and brokers, SASL/SCRAM or mTLS, topic ACLs, secrets in Vault/KMS, Schema Registry with version control, lineage and PII classification (mask account/email in the stream).

## Code example

```python
# Producer security (illustratiu)
KafkaProducer(
    security_protocol="SASL_SSL",
    sasl_mechanism="SCRAM-SHA-512",
    sasl_plain_username=os.environ["KAFKA_USER"],
    sasl_plain_password=os.environ["KAFKA_PASS"],
)
```

## Key points

- Encryption in transit (SSL) and at rest.
- Least-privilege ACLs per producer/consumer.
- Schema Registry — BACKWARD compatibility.
- Access audit and retention per GDPR.

---

[← Step 13](13-optimize-and-scale.md) | [Index](index.md) | [Step 15 →](15-recap-best-practices.md)
