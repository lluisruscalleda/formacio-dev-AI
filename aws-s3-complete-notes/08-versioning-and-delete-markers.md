# Step 8. Versioning & Delete Markers

## 1. What is versioning?

- Keeps **multiple versions** of the same object key.
- Protects against accidental overwrite and deletion.
- **Disabled by default**; enable at the **bucket** level.

## 2. How updates work

- First upload of `report.pdf` → version **v1**.
- Upload same key again → **v2** becomes current; **v1** remains recoverable.

```mermaid
flowchart BT
  v1[v1 — noncurrent]
  v2[v2 — noncurrent]
  v3[v3 — current]
  v1 --> v2 --> v3
```

## 3. Delete marker

- A normal delete in a versioned bucket creates a **delete marker**, not permanent deletion.
- Older versions remain stored.
- Removing the delete marker restores the previous visible version.

```mermaid
flowchart BT
  v1[v1 — noncurrent]
  v2[v2 — noncurrent]
  dm[Delete marker — current]
  v1 --> v2 --> dm
```

## 4. Versioning states

| State | Description |
| :--- | :--- |
| **Unversioned** | No history; new uploads overwrite. |
| **Enabled** | Each upload creates a new version; old versions kept. |
| **Suspended** | Stops new versions; existing versions remain. |

## 5. Important notes

- Every version consumes storage.
- Use **lifecycle** rules to transition or expire old versions.
- Deleting a **specific version ID** is permanent.

## Takeaway

Versioning enables recovery, but old versions add storage cost.

---

[← Prev](07-encryption-and-data-protection.md) | [Index](index.md) | [Next →](09-s3-storage-classes.md)
