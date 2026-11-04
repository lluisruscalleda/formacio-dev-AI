# Step 7. Hashing, Encryption and Encoding

These three concepts are often confused but they serve very different purposes in cybersecurity.

## Comparison Overview

| Concept | Reversible? | Uses Key? | Purpose | Examples |
| :--- | :--- | :--- | :--- | :--- |
| **Encryption** | Yes | Yes | Keep data confidential | AES, DES, RSA |
| **Hashing** | No | No | Ensure data integrity & store passwords | SHA-256, MD5, SHA-1, bcrypt |
| **Encoding** | Yes | No | Change data format for transmission/storage | Base64, ASCII, UTF-8 |

## Why Use Each?

- **Encryption:** Prevents unauthorized access to data.
- **Hashing:** Ensures data is not altered, used for passwords.
- **Encoding:** Ensures data is in a readable/transmittable format.

## Encryption Process

```
Plaintext (Readable Data)
  → Encryption (Algorithm + Key) ← Secret Key
  → Ciphertext (Unreadable Data)
```

## Decryption Process

```
Ciphertext (Unreadable Data)
  → Decryption (Algorithm + Key) ← Secret Key
  → Plaintext (Readable Data)
```

## Hashing Process (One-Way)

```
Input Data → Hash Function (Algorithm) → Hash Value (Fixed Size)
```

**Key points:**

- Same input always gives same hash.
- Small change in input gives completely different hash.
- Hashing cannot be reversed.

## Encoding Process

```
Original Data → Encoding (Format Change) → Encoded Data (Readable in different format)
  → Decoding (Reverse) → Original Data
```

## Real World Examples

| Encryption | Hashing | Encoding |
| :--- | :--- | :--- |
| Your chat in WhatsApp is encrypted. | Passwords are stored as hash, not in plain text. | Base64 is used in email attachments. |
| Bank transactions use encryption. | File integrity verification (checksum). | Data transfer in web APIs. |
| HTTPS uses encryption (TLS/SSL). | Digital signatures. | Converting data between formats. |

---

[← Prev](06-cryptography-fundamentals.md) | [Index](index.md) | [Next →](08-web-application-security.md)
