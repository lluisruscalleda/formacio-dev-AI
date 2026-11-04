# Step 9. OWASP Top Risks

OWASP (Open Web Application Security Project) identifies the most critical security risks in web applications.

## Top Risks

| # | Risk | Description | Example |
| :--- | :--- | :--- | :--- |
| 1 | **Broken Access Control** | Users can access data or actions they shouldn't. | Accessing other users' data. |
| 2 | **Cryptographic Failures** | Sensitive data not properly protected. | Weak encryption, no HTTPS. |
| 3 | **Injection** | Attacker injects malicious code in input. | SQL Injection, Command Injection. |
| 4 | **Insecure Design** | Flaws in design or architecture. | No threat modeling. |
| 5 | **Security Misconfiguration** | Unsafe default configs, exposed services. | Open S3 bucket, debug mode. |
| 6 | **Vulnerable Components** | Using outdated or vulnerable libraries. | Outdated plugins, libraries. |
| 7 | **Identification & Auth Failures** | Weak or broken authentication. | Weak passwords, no MFA. |
| 8 | **Software & Data Integrity Failures** | Code or data is modified by attacker. | Unsigned updates, tampered data. |
| 9 | **Security Logging & Monitoring Failures** | Missing or inadequate logging. | No logs, no alerting. |
| 10 | **Server-Side Request Forgery (SSRF)** | Attacker forces server to make requests. | Accessing internal services. |

## Attack Journey

```
Application (Attack Surface)
  → Vulnerability (Weakness)
  → Exploitation (Attack)
  → Impact (Data Breach, Loss, Downtime)
  → Business Damage (Trust, Money, Reputation)
```

## Risk vs Vulnerability vs Threat

| Term | Definition | Characteristics | Example |
| :--- | :--- | :--- | :--- |
| **Risk** | Potential loss due to threat exploiting a vulnerability. | Depends on impact and likelihood. | Data breach risk due to weak login. |
| **Vulnerability** | Weakness in system, process or code. | Can be exploited by threat. | SQL Injection in login form. |
| **Threat** | Potential cause of an incident. | Can exploit one or more vulnerabilities. | Hacker trying to steal data. |

## Key Takeaways

- Most risks come from poor design, weak auth and misconfiguration.
- Attackers look for the weakest point in your application.
- **Secure every layer:** Code, Config, Access, Data & Monitoring.

## How to Reduce These Risks?

- **Follow Secure SDLC:** Security from design to deployment.
- **Input Validation:** Validate and sanitize all inputs.
- **Use Strong Auth:** MFA, secure passwords, proper sessions.
- **Least Privilege:** Give minimum access required.
- **Keep Updated:** Update frameworks, libraries and plugins.
- **Logging & Monitoring:** Log important events, monitor continuously.
- **Pen Testing:** Test application regularly for vulnerabilities.

## OWASP Resources

- OWASP Top 10
- OWASP Cheat Sheet Series
- OWASP Testing Guide
- OWASP Secure Coding Practices
- OWASP Dependency Check

---

[← Prev](08-web-application-security.md) | [Index](index.md) | [Next →](10-network-security-fundamentals-deep-dive.md)
