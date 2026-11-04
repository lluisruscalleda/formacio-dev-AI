# Step 5. Authentication and Authorization

Authentication verifies who you are. Authorization decides what you are allowed to do.

## Key Concepts

| # | Term | Description | Example |
| :--- | :--- | :--- | :--- |
| 1 | **Authentication** | Verifying the identity of a user or system. | Login with password |
| 2 | **Authorization** | Determining what an authenticated user can access. | Access to dashboard |
| 3 | **Identification** | Claiming an identity (username, email, ID). | Enter username |
| 4 | **MFA (Multi-Factor Auth)** | Using 2 or more factors to verify identity. | Password + OTP |
| 5 | **2FA (Two-Factor Auth)** | Using two authentication factors. | Password + OTP |
| 6 | **Password Security** | Using strong passwords and secure storage. | 12+ chars, symbols |
| 7 | **Session Management** | Managing user sessions securely. | Timeout, Logout |
| 8 | **RBAC (Role-Based Access Control)** | Access based on user roles. | Admin, User, Viewer |
| 9 | **Least Privilege** | Provide minimum access required to perform a task. | Need-to-know |
| 10 | **Access Control** | Overall process of allowing or denying access. | ACL, RBAC, ABAC |

## Authentication vs Authorization

| Authentication (Who are you?) | Authorization (What can you do?) |
| :--- | :--- |
| Verifies the identity of the user. | Determines what resources the user can access. |
| Happens first. | Happens after authentication. |
| Example: Login with username & password, OTP, biometrics. | Example: Access dashboard, edit data, download reports. |
| Answers: "Who are you?" | Answers: "What are you allowed to do?" |

## Authentication Flow

```
User (Enters credentials ID / Password)
  → Authentication System (Verifies identity)
  → MFA / 2FA (Additional factor verification)
  → Access Granted (User is authenticated)
  → Authorization (Check user role & permissions)
  → Resource Access (User can access allowed resources)
```

## Multi-Factor Authentication (Examples)

- **Something you know:** Password, PIN
- **Something you have:** OTP, Security token, Mobile
- **Something you are:** Fingerprint, Face ID, Iris
- **Combination** gives stronger security.

## Benefits

- Prevents unauthorized access.
- Reduces risk of password compromise.
- Protects sensitive data and systems.
- Supports compliance and security policies.
- Improves overall security posture.

---

[← Prev](04-network-security-fundamentals.md) | [Index](index.md) | [Next →](06-cryptography-fundamentals.md)
