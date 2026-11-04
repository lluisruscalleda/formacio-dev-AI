# Step 6. Cryptography Fundamentals

Cryptography is the practice of securing information by converting it into a form that unauthorized users cannot read.

## Key Terms

| # | Term | Description | Example |
| :--- | :--- | :--- | :--- |
| 1 | **Plaintext** | Original readable data. | Hello World |
| 2 | **Ciphertext** | Encrypted unreadable data. | Xgh!@9akL* |
| 3 | **Encryption** | Process of converting plaintext to ciphertext. | Using an algorithm |
| 4 | **Decryption** | Process of converting ciphertext back to plaintext. | Using correct key |
| 5 | **Key** | A secret value used in encryption / decryption. | 12345abcde |
| 6 | **Algorithm** | A set of rules used to perform encryption. | AES, RSA, SHA |

## Encryption and Decryption Process

```
Plaintext (Readable Data)
  → Encryption (Algorithm + Secret Key)
  → Ciphertext (Unreadable Data)
  → Decryption (Algorithm + Secret Key)
  → Plaintext (Readable Data)
```

## Types of Cryptography

### 1. Symmetric Key Cryptography

- Same key is used for encryption and decryption.
- Fast and efficient.
- Key distribution is the main challenge.
- **Examples:** AES, DES, 3DES, Blowfish

### 2. Asymmetric Key Cryptography

- Uses a pair of keys (Public Key & Private Key).
- Public Key is used for encryption.
- Private Key is used for decryption.
- Slower but more secure for key exchange.
- **Examples:** RSA, ECC, Diffie-Hellman

## Digital Signature

- A method to verify the authenticity and integrity of a message.
- Created using Private Key and verified using Public Key.
- Ensures data is from the genuine sender and not tampered.

```
Data → Hash Function → Digital Signature (Private Key)
Verify using Public Key
```

## Hashing

- Converts input data into fixed-size string.
- One-way function (cannot be reversed).
- Used to ensure data integrity.
- **Examples:** MD5, SHA-1, SHA-256

**Hashing example:**

- **Input:** Hello World
- **SHA-256:** `a591a6d40bf420404a011733cfb7b190d62c65bf0bcda32e592e40c37a8e70f`

---

[← Prev](05-authentication-and-authorization.md) | [Index](index.md) | [Next →](07-hashing-encryption-and-encoding.md)
