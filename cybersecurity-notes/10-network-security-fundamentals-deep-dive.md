# Step 10. Network Security Fundamentals (Deep Dive)

Network Security protects data and resources while they are being transmitted over a network.

## Key Concepts

| # | Concept | Description | Example |
| :--- | :--- | :--- | :--- |
| 1 | **Firewall** | Monitors and controls incoming/outgoing traffic. | AWS Security Group |
| 2 | **IDS / IPS** | Detects (IDS) and prevents (IPS) malicious activities. | Snort, Suricata |
| 3 | **VPN (Virtual Private Network)** | Creates a secure encrypted tunnel over a public network. | OpenVPN, IPsec |
| 4 | **Port Scanning** | Attacker scans ports to find open services. | Nmap |
| 5 | **Packet Sniffing** | Captures network packets to steal data. | Wireshark |
| 6 | **Man-in-the-Middle (MITM)** | Attacker sits between two communicating parties. | Ettercap |
| 7 | **DoS / DDoS** | Attacker floods target with traffic to make it unavailable. | LOIC, HOIC |

## Network Security Model

```
User (Client) → Internet → Firewall → Web Server → Database
└──────────── Encrypted Communication ────────────┘
```

## Why Network Security?

- Protects data in transit.
- Prevents unauthorized access.
- Ensures availability of services.
- Defends against multiple attacks.

## Common Network Threats

| Threat | Description | Impact | Example Tools |
| :--- | :--- | :--- | :--- |
| **Port Scanning** | Scanning open ports on target system. | Finds services for attack. | Nmap |
| **Packet Sniffing** | Capturing packets on network. | Steals credentials, sensitive data. | Wireshark |
| **MITM Attack** | Intercepting & altering communication. | Data theft, session hijacking. | Ettercap, Bettercap |
| **DoS / DDoS** | Overloading target with traffic. | Service downtime, loss of availability. | LOIC, HOIC, hping3 |

## Security Controls

- Use Firewalls & ACLs.
- Enable IDS/IPS.
- Use VPN for remote access.
- Regularly patch systems.
- Monitor network traffic.
- Use strong encryption.

## Popular Network Security Tools

- **Nmap:** Network scanning and enumeration tool.
- **Wireshark:** Network protocol analyzer.
- **Snort:** IDS/IPS for real-time traffic analysis.
- **OpenVPN:** Open source VPN solution.
- **pfSense:** Open source firewall & router.

## Pro Tips

- Close unused ports and services.
- Always use encrypted protocols (HTTPS, SSH, VPN).
- Monitor logs and alerts regularly.
- Use segmentation to limit attacker movement.

---

[← Prev](09-owasp-top-risks.md) | [Index](index.md) | [Next →](11-authentication-and-authorization-deep-dive.md)
