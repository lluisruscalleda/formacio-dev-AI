# Step 6. What Does a Vector Database Store?

A vector record usually combines an ID, an embedding and useful payload metadata.

## One stored point / record

| Part | Example | Role |
| :--- | :--- | :--- |
| **ID** | `chunk_001` | Uniquely identifies the record |
| **Vector** | `[0.12, -0.34, 0.81, ...]` | Used for similarity search |
| **Text** | `Java uses try and catch to handle exceptions.` | Returned as evidence / context |
| **Metadata / payload** | `source: java_notes.pdf`, `topic: exceptions`, `page: 12` | Used for filters and traceability |

## Collection structure

**Collection:** `study_notes`

- **Record 1:** `chunk_001` — vector `[0.12, -0.34, ...]` — text `Java ...` — `source=java.pdf`
- **Record 2:** `chunk_002` — vector `[0.56, 0.11, ...]` — text `SQL ...` — `source=sql.pdf`
- **Record 3:** `chunk_003` — vector `[-0.21, 0.73, ...]` — text `Python ...` — `source=python.pdf`

## Collection rules

- Vectors normally use a configured size.
- Choose a distance metric.
- Keep related records together.
- Use stable IDs for updates.

## Why keep metadata?

- Filter by topic or source.
- Show citations.
- Apply access rules.
- Delete or refresh one document.

Original text ≠ vector. Keep text or a retrievable reference if the application must display it.

## Key takeaway

Vector finds the match; payload explains where the match came from.

---

[← Prev](05-measuring-vector-similarity.md) | [Index](index.md) | [Next →](07-how-vector-search-works-internally.md)
