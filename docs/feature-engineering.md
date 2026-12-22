# UniThreat AI — Feature Engineering Specification

UniThreat AI computes a 25-dimensional feature vector for every observed flow.

| # | Feature Name | Formula / Extraction Logic | Expected Normal Range |
|---|---|---|---|
| 1 | `packet_count` | Total packets in flow header | 1 - 50 |
| 2 | `byte_count` | Total observed flow bytes | 64 - 100,000 |
| 3 | `duration_ms` | Elapsed session duration | 1 - 60,000 ms |
| 4 | `bytes_per_packet` | $\text{bytes} / \max(1, \text{packets})$ | 60 - 1,460 |
| 5 | `packet_rate` | $\text{packets} / (\text{duration} + 0.001)$ | 0.1 - 100 /s |
| 6 | `byte_rate` | $\text{bytes} / (\text{duration} + 0.001)$ | 50 - 500,000 B/s |
| 7 | `is_syn_only` | TCP Flags == 'SYN' (1 or 0) | 0 |
| 8 | `is_ack` | TCP Flags contains 'ACK' (1 or 0) | 1 |
| 9 | `is_rst` | TCP Flags contains 'RST' (1 or 0) | 0 |
| 10 | `src_entropy` | Rolling Shannon entropy of Source IPs | 0.70 - 0.95 |
| 11 | `dst_entropy` | Rolling Shannon entropy of Destination IPs | 0.60 - 0.90 |
| 12 | `port_entropy` | Rolling Shannon entropy of Destination Ports | 0.50 - 0.85 |
| 13 | `periodicity_score` | $1 / (1 + 4 \cdot CV_{\Delta t})$ weighted by count | 0.0 - 0.30 |
| 14 | `cv_interval` | Coefficient of variation of beacon intervals | 0.80 - 2.50 |
| 15 | `fanout_rate` | Flow generation rate per second for Source | 0.1 - 5.0 /s |
| 16 | `horizontal_scan_score` | Normalized unique destination IP count | 0.0 - 0.15 |
| 17 | `vertical_scan_score` | Normalized unique destination port count | 0.0 - 0.15 |
| 18 | `dns_query_len` | String character length of DNS query | 10 - 25 |
| 19 | `dns_char_entropy` | Shannon character entropy of query domain | 2.0 - 3.2 bits |
| 20 | `dns_digit_ratio` | Numeric characters / total query length | 0.0 - 0.05 |
| 21 | `dga_score` | Weighted composite score of DGA metrics | 0.0 - 0.20 |
| 22 | `dns_tunnel_score` | Length, subdomain depth, and hex heuristics | 0.0 - 0.15 |
| 23 | `outbound_inbound_ratio` | Outbound bytes / Inbound bytes | 0.5 - 3.0 |
| 24 | `destination_rarity` | Historical inverse frequency of destination IP | 0.05 - 0.20 |
| 25 | `exfiltration_score` | Composite volume, ratio, and rarity score | 0.0 - 0.25 |
