# Step 11. Big data security & governance

## Why security and governance?

- Big data holds **PII**, financial, and operational secrets across distributed cloud services.
- Prevent unauthorized access, enforce **privacy**, and meet **compliance**.
- Governance delivers **quality**, **lineage**, ownership, and trusted discovery.

## Security layers

| Layer | Controls |
|-------|----------|
| **Network** | VPC, private subnets, security groups, VPN, private endpoints |
| **Identity (IAM)** | RBAC, least privilege, SSO |
| **Data** | Encryption at rest and in transit, masking, tokenization |
| **Application** | Secure APIs, authn/z, audit logs |
| **Governance** | Catalog, classification, policies, retention |

## Data security techniques

| Technique | Description |
|-----------|-------------|
| Encryption at rest | Protects objects in S3, ADLS, BigQuery, etc. |
| Encryption in transit | TLS for all client and service traffic |
| RBAC | Role-based permissions on resources |
| Data masking | Hide PII in non-production views |
| Tokenization | Replace sensitive values with tokens |
| Key management | AWS KMS, Azure Key Vault, GCP KMS |
| Auditing | Who accessed what and when |

## Governance components

```mermaid
flowchart TB
  DG[Data governance]
  DG --> CAT[Data catalog]
  DG --> META[Metadata management]
  DG --> LIN[Data lineage]
  DG --> POL[Access policies]
  DG --> OWN[Data ownership]
  DG --> LIFE[Lifecycle retention]
  DG --> COMP[Compliance]
  DG --> DQ[Data quality]
```

## Common cloud tools

| Category | AWS | Azure | GCP |
|----------|-----|-------|-----|
| Identity | IAM | Azure AD | Cloud IAM |
| KMS | KMS | Key Vault | Cloud KMS |
| Catalog | Glue Catalog | Purview | Data Catalog |
| Governance | Lake Formation | Purview | Dataplex |
| Data quality | Glue DataBrew | Data Factory DQ | Dataplex DQ |
| Audit | CloudTrail | Azure Monitor | Cloud Audit Logs |
| Lake access | Lake Formation | ADLS ACL/RBAC | BigLake / IAM |

## Data access in a data lake

```mermaid
flowchart TB
  USR[Users / roles\nengineer analyst scientist] --> IAM[IAM / RBAC policies]
  IAM --> RAW[Raw zone\nrestricted]
  IAM --> PROC[Processed zone\nrole-based]
  IAM --> CUR[Curated zone\nBI access]
```

## Compliance standards

| Standard | Purpose |
|----------|---------|
| GDPR | EU personal data privacy |
| HIPAA | US healthcare data |
| PCI DSS | Payment card security |
| ISO 27001 | Information security management |
| SOC 2 | Security, availability, confidentiality controls |

## Best practices

- Least privilege and periodic access reviews
- Encrypt data at rest and in transit
- Central IAM and SSO
- Catalog, lineage, and classification
- Monitor and audit continuously
- Document retention and deletion
- Align with industry regulations

## Takeaway

Security protects data; **governance** makes it **findable, trustworthy, and compliant** at lake scale.

---

[← Prev](10-big-data-on-cloud.md) | [Index](index.md) | [Next →](12-complete-real-time-big-data-architecture.md)
