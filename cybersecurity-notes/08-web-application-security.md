# Step 8. Web Application Security

Web application security is the practice of protecting websites and web applications from attacks and unauthorized access.

## Common Web Vulnerabilities

| # | Vulnerability | Description | Example |
| :--- | :--- | :--- | :--- |
| 1 | **SQL Injection** | Attacker injects SQL queries to manipulate database. | `' OR '1'='1` |
| 2 | **Cross-Site Scripting (XSS)** | Attacker injects malicious scripts in web pages. | `<script>alert(1)</script>` |
| 3 | **Cross-Site Request Forgery (CSRF)** | Tricks user to perform unwanted actions. | Transfer money, change email. |
| 4 | **Broken Authentication** | Weak login/session management. | Weak passwords, no session expiry. |
| 5 | **Broken Access Control** | Unauthorized access to restricted pages. | Accessing admin panel. |
| 6 | **Security Misconfiguration** | Incorrect or insecure configuration. | Default credentials, open ports. |
| 7 | **Sensitive Data Exposure** | Exposing sensitive data without protection. | Storing passwords in plaintext. |
| 8 | **Insufficient Input Validation** | Not validating user input properly. | Script/SQL injection. |
| 9 | **Using Vulnerable Components** | Using outdated or vulnerable libraries. | Old plugins, frameworks. |
| 10 | **Insecure Deserialization** | Unsafe deserialization of untrusted data. | Java deserialization attacks. |

## Web Application Architecture (Simple Flow)

Attacks can happen at any point if security is weak.

```
User (Browser) → Web Server (Apache/Nginx) → Application (Logics) → Database (MySQL) → Response (HTML/JSON)
```

## Where Attacks Happen?

| Layer | What | Examples |
| :--- | :--- | :--- |
| **Input Layer** | User inputs, forms, search boxes. | SQLi, XSS |
| **Authentication Layer** | Login, session, token handling. | Brute Force, Session Hijack |
| **Authorization Layer** | Access to pages, APIs, resources. | IDOR, Privilege Escalation |
| **Application Logic** | Business rules, workflows. | CSRF, Logic Flaws |
| **Data Layer** | Database queries, data storage. | SQLi, Data Leakage |
| **Configuration Layer** | Server, app configs, permissions. | Misconfiguration |

## Good Security Practices

- Validate all user inputs.
- Use parameterized queries.
- Encode output to prevent XSS.
- Use strong authentication.
- Implement proper access control.
- Keep software & libraries updated.
- Use HTTPS everywhere.
- Log and monitor activities.
- Follow OWASP guidelines.

## OWASP Top 3 to Remember

| Vulnerability | What it is | How to Prevent |
| :--- | :--- | :--- |
| **SQL Injection** | Attacker manipulates SQL queries via input. | Use prepared statements, input validation. |
| **XSS** | Attacker injects malicious script in web page. | Encode output, validate input, use Content Security Policy. |
| **CSRF** | Attacker tricks user to perform unwanted actions. | Use CSRF tokens, same-site cookies, re-authenticate sensitive actions. |

## Key point

Most web attacks happen because of invalid input, weak authentication and poor access control. Secure every layer of your application!

---

[← Prev](07-hashing-encryption-and-encoding.md) | [Index](index.md) | [Next →](09-owasp-top-risks.md)
