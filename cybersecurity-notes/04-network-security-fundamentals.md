# Step 4. Network Security Fundamentals

Network security is the practice of protecting the integrity, confidentiality and availability of data as it is transmitted over networks.

## Key Components

| # | Component | Description | Example |
| :--- | :--- | :--- | :--- |
| 1 | **Firewall** | Monitors and controls incoming and outgoing network traffic. | pfSense, FortiGate |
| 2 | **Proxy** | Acts as an intermediary between client and server. | Squid Proxy |
| 3 | **IDS** | Intrusion Detection System — detects suspicious activity. | Snort IDS |
| 4 | **IPS** | Intrusion Prevention System — blocks malicious activity. | Suricata IPS |
| 5 | **VPN** | Creates secure encrypted tunnel over public network. | OpenVPN |
| 6 | **Network Segmentation** | Divides network into smaller segments. | VLANs |
| 7 | **DMZ** | Demilitarized Zone — isolates public facing services. | Web Server Zone |
| 8 | **Secure Architecture** | Multiple layers of security to reduce risk. | Defense in Depth |
| 9 | **Port Security** | Controls which ports are open/allowed. | 80 (HTTP), 443 (HTTPS) |

## Typical Network Security Layout

```
Internet
  → Firewall (+ IDS/IPS)
  → DMZ (Web Server, Mail Server)
  → Internal Firewall (+ IDS/IPS)
  → Internal Network (Users, App Server, Database)
  ↳ VPN ← Remote Users (secure remote access)
```

## How These Work Together

- Firewall blocks unwanted traffic.
- IDS detects suspicious activity and alerts.
- IPS blocks / prevents malicious activity.
- DMZ keeps public services isolated.
- VPN allows secure remote access.
- Segmentation limits damage if one part is compromised.

## Takeaway: Benefits

- Prevents unauthorized access.
- Protects data in transit.
- Reduces attack surface.
- Helps in detecting and stopping attacks early.
- Improves overall system reliability.

---

[← Prev](03-common-cyber-attacks.md) | [Index](index.md) | [Next →](05-authentication-and-authorization.md)
