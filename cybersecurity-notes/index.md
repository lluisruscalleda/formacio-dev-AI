# Cybersecurity Notes — 15 Steps

Formacio study document · Foundation: **CIA triad** (Confidentiality, Integrity, Availability)

This documentation follows the «Cybersecurity Notes» carousel: definitions, threat types, network and web security, cryptography, OWASP risks, and secure coding — transcribed from the handwritten study sheets.

## High-level flow

```mermaid
flowchart LR
  T[Threat] --> V[Vulnerability]
  V --> E[Exploitation]
  E --> I[Impact]
  I --> D[Defense layers]
  D --> CIA[CIA triad goals]
```

## Table of contents

| Step | Topic | Description |
|------|--------|-------------|
| 1 | [What is Cybersecurity?](01-what-is-cybersecurity.md) | Protect systems and data; CIA triad and risk vocabulary |
| 2 | [Types of Cyber Threats](02-types-of-cyber-threats.md) | Malware, human, network, and application threat categories |
| 3 | [Common Cyber Attacks](03-common-cyber-attacks.md) | Phishing, credential attacks, DoS, and attack lifecycle |
| 4 | [Network Security Fundamentals](04-network-security-fundamentals.md) | Firewall, IDS/IPS, VPN, DMZ, segmentation, defense in depth |
| 5 | [Authentication and Authorization](05-authentication-and-authorization.md) | Identity vs access, MFA factors, RBAC, and auth flow |
| 6 | [Cryptography Fundamentals](06-cryptography-fundamentals.md) | Symmetric/asymmetric crypto, hashing, digital signatures |
| 7 | [Hashing, Encryption and Encoding](07-hashing-encryption-and-encoding.md) | Compare reversible encryption, one-way hashing, and encoding |
| 8 | [Web Application Security](08-web-application-security.md) | Common web vulns, architecture layers, OWASP top 3 |
| 9 | [OWASP Top Risks](09-owasp-top-risks.md) | OWASP Top 10, risk vs threat vs vulnerability, mitigation |
| 10 | [Network Security Fundamentals (Deep Dive)](10-network-security-fundamentals-deep-dive.md) | Network threats table, tools (Nmap, Wireshark, Snort), controls |
| 11 | [Authentication and Authorization (Deep Dive)](11-authentication-and-authorization-deep-dive.md) | MFA factors, DAC/MAC/RBAC/ABAC, access control flow |
| 12 | [Malware Threats and Social Engineering](12-malware-threats-and-social-engineering.md) | Malware types, phishing variants, social engineering lifecycle |
| 13 | [Cryptography Basics](13-cryptography-basics.md) | Crypto goals, symmetric vs asymmetric comparison, algorithms |
| 14 | [Secure Coding Practices](14-secure-coding-practices.md) | OWASP coding risks, checklist, SQLi vulnerable vs secure code |
| 15 | [Web Security Basics](15-web-security-basics.md) | SQLi/XSS examples, security headers, web hardening |
