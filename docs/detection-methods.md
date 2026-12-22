# UniThreat AI — Detection Methodology & Threat Engines

UniThreat AI employs a 4-layer hybrid scoring model combining rule-based heuristics, statistical Z-score baseline deviations, supervised ensemble classification, and unsupervised isolation anomaly detection.

## 1. Volumetric & Protocol DDoS
- **SYN Flood**: Monitored through `syn_rate` and `syn_ack_ratio`. A sudden collapse in Destination IP entropy paired with rapid SYN arrivals triggers CRITICAL alerts.
- **UDP Amplification & Reflection**: Identified by high packet velocity on ports 53 (DNS), 123 (NTP), or 1900 (SSDP) with elevated byte-to-packet ratios.
- **Spoofed-Source Floods**: Characterized by sudden dispersion of randomized source IPs targeting a single victim host.

## 2. Botnet C2 Beaconing
- **Periodicity Analysis**: Inter-arrival times ($\Delta t$) between recurrent source-destination pairs are analyzed for variance.
- **Coefficient of Variation ($CV$)**:
  $$\text{CV} = \frac{\sigma_{\Delta t}}{\mu_{\Delta t}}$$
- Strict periodic heartbeats ($CV < 0.15$) with sample counts $\ge 4$ receive high `periodicity_score` without payload inspection.

## 3. DGA (Domain Generation Algorithm) & DNS Tunnelling
- **DGA Domains**: Analyzed via character Shannon entropy, consonant-vowel transitions, numeric digit ratios, and English bigram likelihood.
- **DNS Tunnelling**: Characterized by excessive query string length ($> 35$ characters), deep subdomain nesting ($\ge 2$), and high-frequency TXT/NULL record types carrying exfiltrated payloads.

## 4. Encrypted Session Malware
- **JA3 / JA4 Fingerprinting**: Passive hash matching of SSL/TLS Client Hello parameters (Cipher Suites, Extensions, Elliptic Curves).
- **Behavioral TLS Anomaly**: Analyzes initial burst packet sizes and inter-packet timing without decrypting payloads.

## 5. Reconnaissance & Port Scanning
- **Horizontal Scanning**: Rapid connection attempts across wide IP subnets on fixed ports (`horizontal_scan_score`).
- **Vertical Scanning**: Sequential connection attempts across multiple ports on a single host (`vertical_scan_score`).

## 6. Data Exfiltration
- **Volume Asymmetry**: Outbound-to-inbound byte ratio exceeding $15:1$ on sustained sessions.
- **Destination Rarity**: Statistical tracking of first-seen or historically rare external target IPs.
