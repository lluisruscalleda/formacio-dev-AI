# Step 13. Cryptography Basics

Cryptography is the practice of securing information by converting it into a form that is unreadable to unauthorized users.

## Key Terms

1. **Plaintext:** Original readable data.
2. **Ciphertext:** Encrypted unreadable data.
3. **Encryption:** Process of converting plaintext to ciphertext.
4. **Decryption:** Process of converting ciphertext back to plaintext.
5. **Key:** Secret value used in encryption/decryption.

## Goals of Cryptography

- Confidentiality
- Integrity
- Authentication
- Non-repudiation

## Types of Cryptography

### 1. Symmetric Key Cryptography

- Same key is used for both encryption and decryption.
- Faster and suitable for large data.
- Key must be shared securely.
- **Examples:** AES, DES, 3DES, Blowfish

### 2. Asymmetric Key Cryptography

- Uses a pair of keys: Public Key and Private Key.
- Public key encrypts, private key decrypts (and vice-versa).
- Slower but more secure for key exchange.
- **Examples:** RSA, ECC, DSA

## Symmetric vs Asymmetric

| Feature | Symmetric | Asymmetric |
| :--- | :--- | :--- |
| **Keys Used** | One secret key | Two keys (Public + Private) |
| **Speed** | Faster | Slower |
| **Key Distribution** | Difficult (need to share secret key) | Easy (public key can be shared) |
| **Use Case** | Encrypt bulk data | Secure key exchange, digital signature |

## How Encryption Works

```
Plaintext + Key → Encryption Algorithm → Ciphertext (locked)
Ciphertext + Key → Decryption Algorithm → Plaintext
```

**Real life analogy:** Think of encryption like a locked box. Only someone with the correct key can unlock and read what's inside.

## Common Algorithms

- **AES (Advanced Encryption Standard):** Strong symmetric encryption algorithm.
- **RSA (Rivest-Shamir-Adleman):** Asymmetric algorithm for secure key exchange.
- **SHA (Secure Hash Algorithm):** Hashing algorithm used for integrity.
- **MD5 (Message Digest 5):** Older hashing algorithm (not secure for collisions).
- **ECC (Elliptic Curve Cryptography):** Asymmetric algorithm with smaller key sizes.

## Pro Tips

- Use AES for data encryption.
- Use RSA/ECC for key exchange.
- Always store keys securely.
- Never hardcode keys in code.
- Use HTTPS for secure data transmission.

---

[← Prev](12-malware-threats-and-social-engineering.md) | [Index](index.md) | [Next →](14-secure-coding-practices.md)
