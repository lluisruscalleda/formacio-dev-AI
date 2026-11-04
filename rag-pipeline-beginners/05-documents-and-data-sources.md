# Step 5. Documents & Data Sources

## Common sources

- PDFs
- Word documents
- Text files / Markdown
- Webpages
- CSV / Excel files
- JSON files
- SQL databases
- APIs
- Tickets / user stories
- Source code

## What is stored with each chunk? (metadata)

| Metadata | Example |
| :--- | :--- |
| source | refund-policy.pdf |
| page | 12 |
| title | Cancellation Rules |
| department | Billing |
| created_at | 2026-10-01 |
| access_level | internal |

## From source to document format

```
Raw Sources → Type-specific Loaders → Common Document Format
```

## Sample document (after loading)

```
text: "Refunds are processed within..."
metadata: {
  source: "refund-policy.pdf",
  page: 12,
  title: "Cancellation Rules",
  access_level: "internal"
}
```

## Why metadata matters

- Filter by tenant / department
- Show citations
- Enforce permissions
- Trace original source

## Data quality checklist

- Current and up to date
- Trusted and from reliable sources
- Readable and well formatted
- Permission-safe
- Not duplicated

## Key takeaway

Good RAG begins with clean, trusted and traceable source data.

---

[← Prev](04-core-rag-components.md) | [Index](index.md) | [Next →](06-loading-and-preprocessing.md)
