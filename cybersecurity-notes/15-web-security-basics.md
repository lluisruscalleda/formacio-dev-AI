# Step 15. Web Security Basics

Web security focuses on protecting websites and web applications from attacks and unauthorized access.

## Common Web Threats

1. **SQL Injection:** Attacker injects SQL queries via input fields.
2. **Cross-Site Scripting (XSS):** Injecting malicious scripts in web pages.
3. **Cross-Site Request Forgery (CSRF):** Tricking users into unwanted actions.
4. **Broken Authentication:** Weak login, session management issues.
5. **Sensitive Data Exposure:** Exposing data due to poor encryption.
6. **Security Misconfiguration:** Incorrect server or application config.
7. **Insecure Deserialization:** Unsafe deserialization of untrusted data.
8. **Using Components with Known Vulnerabilities:** Outdated libraries/plugins.

## OWASP Top 5 (2021)

- **A01:** Broken Access Control
- **A02:** Cryptographic Failures
- **A03:** Injection
- **A04:** Insecure Design
- **A05:** Security Misconfiguration

## SQL Injection Example

**User input:**

- `username: admin' --`
- `password: any`

**Vulnerable query:**

```sql
SELECT * FROM users WHERE username = 'admin' -- ' AND password = 'any';
```

**Result:** The condition becomes always true because the rest of the query is commented out. All users are returned — **Unauthorized access!**

**Prevention:**

- Use parameterized queries.
- Validate and sanitize inputs.
- Use least privilege for DB user.
- Avoid dynamic SQL.

## Cross-Site Scripting (XSS) Example

**User input:** `<script>alert('XSS');</script>`

**Vulnerable app:** The application displays this user input directly on the webpage.

**Browser output:** An alert box pops up and the script executes in the victim's browser.

**Prevention:**

- Encode output before display.
- Use Content Security Policy (CSP).
- Validate user inputs.
- Use frameworks with auto-escaping.

## Important Security Headers

| Header | Purpose | Example Value |
| :--- | :--- | :--- |
| **Content-Security-Policy (CSP)** | Prevent XSS, code injection | `default-src 'self'` |
| **X-Content-Type-Options** | Prevent MIME type sniffing | `nosniff` |
| **X-Frame-Options** | Prevent clickjacking attacks | `DENY` |
| **Strict-Transport-Security (HSTS)** | Force HTTPS connections | `max-age=31536000; includeSubDomains` |
| **Referrer-Policy** | Control referrer information | `no-referrer-when-downgrade` |
| **Permissions-Policy** | Control browser features | `geolocation=(), camera=()` |

## Web Security Best Practices

- Keep systems, libraries, and frameworks updated.
- Use HTTPS everywhere.
- Implement authentication & authorization properly.

## Remember

Security is not a feature, it is a…

---

[← Prev](14-secure-coding-practices.md) | [Index](index.md)
