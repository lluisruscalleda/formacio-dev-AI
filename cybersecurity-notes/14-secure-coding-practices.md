# Step 14. Secure Coding Practices

Secure coding means writing code that is resilient to attacks and protects data, users and systems.

## Why Secure Coding?

- Prevents vulnerabilities in application.
- Protects sensitive data.
- Builds trust with users.
- Reduces cost of fixing security issues later.

## Secure Coding Principles

- Validate all inputs
- Use least privilege
- Handle errors safely
- Keep code and dependencies updated
- Protect data in transit and at rest

## Common Coding Vulnerabilities (OWASP Top 5)

| Vulnerability | Description | Example |
| :--- | :--- | :--- |
| 1. Injection | Attacker sends malicious input to alter queries or commands. | SQL Injection, OS Command Injection |
| 2. Broken Authentication | Weak or missing authentication allows attackers to compromise accounts. | Weak password policy, no MFA |
| 3. Sensitive Data Exposure | Sensitive data is not properly protected. | Plain text passwords, exposed API keys |
| 4. Cross-Site Scripting (XSS) | Attacker injects malicious scripts in web pages. | Reflected, Stored, DOM XSS |
| 5. Security Misconfiguration | Improper configuration exposes system. | Default credentials, open ports |

## Best Practices

1. **Input Validation:** Validate and sanitize all inputs.
2. **Output Encoding:** Encode output to prevent XSS.
3. **Parameterized Queries:** Use prepared statements to prevent SQL Injection.
4. **Authentication & Authorization:** Implement strong auth and role based access.
5. **Error Handling:** Don't expose stack traces or internal errors.
6. **Logging & Monitoring:** Log security events and monitor regularly.
7. **Keep Dependencies Updated:** Regularly update libraries and frameworks.

## Do's and Don'ts

**Do:**

- Validate, sanitize and encode data.
- Use least privilege.
- Use secure libraries and frameworks.
- Test code for vulnerabilities.

**Don't:**

- Hardcode secrets or credentials.
- Trust user input.
- Ignore security in testing.

## Secure Coding Checklist

| Checklist Item | Status |
| :--- | :--- |
| Input validation implemented | |
| Parameterized queries used | |
| Sensitive data encrypted | |
| Strong authentication in place | |
| Error handling is secure | |
| Dependencies are up to date | |
| Code reviewed for security | |

## Example: SQL Injection (Vulnerable vs Secure)

**Vulnerable code:**

```java
String query = "SELECT * FROM users WHERE username = '"
               + userInput + "' and password = '" + password + "';";
Statement stmt = conn.createStatement();
ResultSet rs = stmt.executeQuery(query);
```

**Secure code (Using PreparedStatement):**

```java
String query = "SELECT * FROM users WHERE username = ? AND password = ?";
PreparedStatement ps = conn.prepareStatement(query);
ps.setString(1, userInput);
ps.setString(2, password);
ResultSet rs = ps.executeQuery();
```

---

[← Prev](13-cryptography-basics.md) | [Index](index.md) | [Next →](15-web-security-basics.md)
