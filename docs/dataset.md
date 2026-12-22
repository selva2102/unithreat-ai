# UniThreat AI — Synthetic Telemetry Dataset & Schema

The system includes a generator (`ml/training/generate_dataset.py`) providing 4,000+ balanced records covering benign traffic and all 7 attack vectors.

## Class Distribution
- **Benign Traffic** (2,000 flows): Web HTTP/HTTPS, DNS queries, SSH sessions, internal telemetry.
- **DDoS - SYN Flood** (300 flows): High packet velocity, SYN flags without ACKs, entropy drop.
- **DDoS - UDP Amplification** (300 flows): High byte-to-packet ratio targeting port 53/123.
- **Botnet C2 Beaconing** (300 flows): Periodic 30s inter-arrival intervals with $CV < 0.05$.
- **DGA Queries** (300 flows): High character entropy ($> 4.2$) and high digit ratio.
- **DNS Tunnelling** (300 flows): Deep base32/hex subdomains with TXT query types.
- **Reconnaissance** (300 flows): Horizontal subnet sweeps and vertical port scans.
- **Data Exfiltration** (300 flows): Multi-megabyte outbound transfers ($> 20:1$ ratio) to rare destinations.
