# Step 11. Authentication and Authorization (Deep Dive)

Authentication verifies who you are. Authorization determines what you can do.

## Authentication vs Authorization

| Authentication (Verify Identity) | Authorization (Access Control) |
| :--- | :--- |
| Proves the user is who they claim to be. | Determines what resources a user can access. |
| Example: Login with username & password, OTP, Biometric. | Based on roles, permissions or policies. |
| Answers: "Who are you?" | Example: Access to admin panel, view reports. |
| | Answers: "What can you do?" |

## Authentication Factors (MFA)

| Something You Know | Something You Have | Something You Are |
| :--- | :--- | :--- |
| Password | OTP (One-Time Password) | Fingerprint |
| PIN | Mobile Device | Face Recognition |
| Security Questions | Hardware Token | Retina / Iris Scan |

## Common Authentication Methods

1. **Password Based:** Traditional username/password login.
2. **OTP Based:** One-time password sent via SMS/Email/Authenticator app.
3. **Biometric:** Uses fingerprint, face, iris etc.
4. **Token Based:** Uses hardware or software tokens.
5. **Certificate Based:** Uses digital certificates to verify identity.

## Best Practices

- Use MFA wherever possible.
- Avoid weak passwords.
- Enforce account lockout policy.
- Regularly review user access.
- Follow Principle of Least Privilege.

## Authorization Models

| Model | Description | Example |
| :--- | :--- | :--- |
| **DAC** (Discretionary Access Control) | Resource owner decides who can access. | File permissions in OS |
| **MAC** (Mandatory Access Control) | Access based on fixed policies & security labels. | Military systems |
| **RBAC** (Role-Based Access Control) | Access granted based on user roles. | Admin, User, Manager roles |
| **ABAC** (Attribute-Based Access Control) | Access based on attributes of user, resource, environment. | Time, Location, Device, Role |

## Common Access Control Best Practices

- Grant minimum access required to perform tasks.
- Regularly audit & revoke unnecessary access.
- Use strong password policies and MFA.
- Segregate duties for critical operations.
- Monitor and log access to sensitive resources.

## Access Control Flow

```
User Request
  → Authenticate (Who are you?)
      → Fail → Access Denied
      → Success → Authorize (What can you do?)
          → No Permission → Access Denied
          → Success → Access Granted
```

---

[← Prev](10-network-security-fundamentals-deep-dive.md) | [Index](index.md) | [Next →](12-malware-threats-and-social-engineering.md)
