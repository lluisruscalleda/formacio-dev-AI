# Step 4. Naming, Metadata & Tags

## 1. Bucket naming rules

- Length: **3–63** characters.
- Allowed: lowercase letters, numbers, periods (`.`), hyphens (`-`).
- Must start and end with a letter or number.
- Must be **globally unique** across AWS.
- Avoid IP-address-style names.

| Valid | Invalid |
| :--- | :--- |
| `my-demo-bucket` | `My_Bucket` (uppercase, underscore) |
| `logs.example.com` | `192.168.1.1` (IP-style) |

## 2. Object metadata

- **System metadata** — e.g. `Content-Type`, `Content-Length`.
- **User-defined metadata** — custom key-value pairs.
- Set at upload or when copying the object.

## 3. Object tags

- Up to **10** key-value tags per object.
- Useful for cost allocation, lifecycle rules, and access control.

## 4. Metadata vs tags

| Feature | Metadata | Tags |
| :--- | :--- | :--- |
| **What it is** | Stored with the object | Separate key-value labels |
| **Purpose** | Describes content | Classifies and manages objects |
| **How to change** | Copy object with new metadata | Update directly on object |

Example object `report.pdf`:

| Metadata | Tags |
| :--- | :--- |
| `Content-Type = application/pdf` | `Project = AWS` |
| `Content-Length = 204800` | `Env = Dev` |

## Takeaway

Use clear keys, useful metadata, and consistent tags.

---

[← Prev](03-create-a-bucket-and-manage-objects.md) | [Index](index.md) | [Next →](05-permissions-and-access-control.md)
