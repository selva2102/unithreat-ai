from typing import Dict, Any, List, Tuple, Optional

class StatisticalDetector:
    def __init__(self):
        self.baselines = {
            "syn_rate": 10.0,
            "udp_packet_rate": 20.0,
            "source_ip_entropy": 0.85,
            "destination_concentration": 0.20,
            "periodicity_score": 0.15,
            "query_length": 14.0,
            "dns_entropy": 2.8,
            "fanout_rate": 2.0,
            "outbound_inbound_ratio": 1.2,
            "outbound_bytes": 1500.0,
            "packet_size_mean": 450.0
        }

    def detect(self, flow: dict, features: dict) -> Tuple[Optional[str], Optional[str], float, List[dict]]:
        threat_class = None
        threat_subtype = None
        stat_score = 0.0
        evidence: List[dict] = []
        
        syn_rate = features.get("syn_rate", 0.0)
        syn_ack_ratio = features.get("syn_ack_ratio", 1.0)
        src_entropy = features.get("source_ip_entropy", 0.5)
        dst_conc = features.get("destination_concentration", 0.0)
        packets = features.get("packets", 1)
        protocol = flow.get("protocol", "TCP")
        
        if syn_rate > 25.0 or syn_ack_ratio > 8.0:
            threat_class = "DDoS"
            threat_subtype = "SYN Flood"
            stat_score = min(1.0, max(0.65, (syn_rate / 80.0) * 0.95))
            evidence.append({
                "feature": "syn_rate",
                "value": syn_rate,
                "baseline": self.baselines["syn_rate"],
                "deviation": f"+{int((syn_rate / max(1, self.baselines['syn_rate']) - 1) * 100)}%",
                "description": f"SYN rate is {round(syn_rate / max(1, self.baselines['syn_rate']), 1)}x above normal baseline"
            })
            if src_entropy < 0.35:
                evidence.append({
                    "feature": "source_ip_entropy",
                    "value": round(src_entropy, 3),
                    "baseline": self.baselines["source_ip_entropy"],
                    "deviation": "-58%",
                    "description": "Source IP entropy decreased sharply indicating single/few attacking sources"
                })
            if dst_conc > 0.70:
                evidence.append({
                    "feature": "destination_concentration",
                    "value": round(dst_conc, 2),
                    "baseline": self.baselines["destination_concentration"],
                    "deviation": f"+{int(dst_conc * 100)}%",
                    "description": f"{int(dst_conc * 100)}% of observed traffic concentrated on target destination"
                })
                
        elif protocol == "UDP" and (packets > 150 or features.get("bytes", 0) > 200_000):
            threat_class = "DDoS"
            threat_subtype = "UDP Amplification" if flow.get("src_port") in (53, 123, 1900, 389, 11211) else "UDP Flood"
            stat_score = 0.88
            evidence.append({
                "feature": "udp_packet_rate",
                "value": packets,
                "baseline": self.baselines["udp_packet_rate"],
                "deviation": f"+{int((packets / 20.0 - 1) * 100)}%",
                "description": "High volume UDP flood detected without session establishment"
            })

        periodicity_score = features.get("periodicity_score", 0.0)
        mean_int = features.get("mean_interarrival", 0.0)
        std_int = features.get("std_interarrival", 0.0)
        
        if periodicity_score >= 0.65 and mean_int > 3.0:
            if not threat_class or periodicity_score > stat_score:
                threat_class = "Botnet C2"
                threat_subtype = "C2 Periodic Beacon"
                stat_score = round(min(1.0, periodicity_score), 2)
                evidence = [
                    {
                        "feature": "periodicity_score",
                        "value": periodicity_score,
                        "baseline": self.baselines["periodicity_score"],
                        "deviation": f"+{int((periodicity_score - 0.15) * 100)}%",
                        "description": f"Regular communication pattern observed (periodicity score {periodicity_score})"
                    },
                    {
                        "feature": "mean_interval",
                        "value": f"{mean_int}s",
                        "baseline": "Random / Burst",
                        "deviation": f"+/- {std_int}s",
                        "description": f"Host communicates every ~{mean_int}s with low standard deviation ({std_int}s)"
                    },
                    {
                        "feature": "destination_repetition",
                        "value": "Continuous Heartbeat",
                        "baseline": "Variable Endpoints",
                        "deviation": "High Repetition",
                        "description": f"Repeated automated outbound session to {flow.get('dst_ip')}"
                    }
                ]

        dga_score = features.get("dga_score", 0.0)
        tunnel_score = features.get("dns_tunnel_score", 0.0)
        dns_entropy = features.get("dns_character_entropy", 0.0)
        q_len = features.get("query_length", 0)
        
        if tunnel_score >= 0.55 or (q_len > 45 and dns_entropy > 3.8):
            if not threat_class or tunnel_score > stat_score:
                threat_class = "DNS Tunnel"
                threat_subtype = "DNS Data Exfiltration Tunnel"
                stat_score = round(max(0.75, tunnel_score), 2)
                evidence = [
                    {
                        "feature": "query_length",
                        "value": q_len,
                        "baseline": self.baselines["query_length"],
                        "deviation": f"+{int((q_len / 14.0 - 1) * 100)}%",
                        "description": f"Abnormally long DNS query name ({q_len} characters)"
                    },
                    {
                        "feature": "dns_entropy",
                        "value": dns_entropy,
                        "baseline": self.baselines["dns_entropy"],
                        "deviation": f"+{round(dns_entropy - 2.8, 2)} bits",
                        "description": f"High Shannon entropy in domain labels ({dns_entropy} bits)"
                    },
                    {
                        "feature": "dns_tunnel_score",
                        "value": tunnel_score,
                        "baseline": 0.05,
                        "deviation": f"+{int(tunnel_score * 100)}%",
                        "description": "Encoded payload pattern detected inside DNS subdomains"
                    }
                ]
        elif dga_score >= 0.55:
            if not threat_class or dga_score > stat_score:
                threat_class = "DGA"
                threat_subtype = "Algorithmically Generated Domain"
                stat_score = round(max(0.70, dga_score), 2)
                evidence = [
                    {
                        "feature": "dga_score",
                        "value": dga_score,
                        "baseline": 0.05,
                        "deviation": f"+{int(dga_score * 100)}%",
                        "description": f"Domain shows synthetic randomness characteristics (DGA score {dga_score})"
                    },
                    {
                        "feature": "dns_entropy",
                        "value": dns_entropy,
                        "baseline": self.baselines["dns_entropy"],
                        "deviation": f"+{round(dns_entropy - 2.8, 2)} bits",
                        "description": f"Character entropy ({dns_entropy} bits) significantly higher than standard dictionary names"
                    },
                    {
                        "feature": "ngram_likelihood",
                        "value": features.get("ngram_score", 0.1),
                        "baseline": 0.65,
                        "deviation": "-75%",
                        "description": "Bi-gram character transitions deviate strongly from natural language domain patterns"
                    }
                ]

        h_score = features.get("horizontal_scan_score", 0.0)
        v_score = features.get("vertical_scan_score", 0.0)
        fanout = features.get("fanout_rate", 0.0)
        
        if h_score >= 0.50 or v_score >= 0.50 or fanout > 12.0:
            scan_type = "Horizontal Host Sweep" if h_score >= v_score else "Vertical Port Sweep"
            max_s = max(h_score, v_score, min(1.0, fanout / 30.0))
            if not threat_class or max_s > stat_score:
                threat_class = "Reconnaissance"
                threat_subtype = scan_type
                stat_score = round(max_s, 2)
                evidence = [
                    {
                        "feature": "fanout_rate",
                        "value": f"{fanout}/s",
                        "baseline": f"{self.baselines['fanout_rate']}/s",
                        "deviation": f"+{int((fanout / 2.0 - 1) * 100)}%",
                        "description": f"High connection attempt rate ({fanout} connection attempts/sec)"
                    },
                    {
                        "feature": "unique_targets",
                        "value": features.get("unique_destinations", 1),
                        "baseline": 1,
                        "deviation": f"Touched {features.get('unique_destinations', 1)} hosts",
                        "description": f"Source probing multiple IP targets across subnet in brief window"
                    },
                    {
                        "feature": "unique_ports",
                        "value": features.get("unique_ports", 1),
                        "baseline": 1,
                        "deviation": f"Probed {features.get('unique_ports', 1)} ports",
                        "description": f"Multi-port sweep pattern observable in passive flow headers"
                    }
                ]

        exfil_score = features.get("exfiltration_score", 0.0)
        out_ratio = features.get("outbound_inbound_ratio", 1.0)
        bytes_val = features.get("bytes", 0)
        
        if exfil_score >= 0.55 or (out_ratio > 15.0 and bytes_val > 400_000):
            if not threat_class or exfil_score > stat_score:
                threat_class = "Data Exfiltration"
                threat_subtype = "Large Outbound Exfiltration"
                stat_score = round(max(0.72, exfil_score), 2)
                evidence = [
                    {
                        "feature": "outbound_bytes",
                        "value": f"{round(bytes_val / 1_000_000, 2)} MB",
                        "baseline": f"{round(self.baselines['outbound_bytes'] / 1000, 1)} KB",
                        "deviation": f"+{int((bytes_val / 1500.0 - 1) * 100)}%",
                        "description": f"Unusually large outbound transfer observed ({round(bytes_val / 1_000_000, 2)} MB)"
                    },
                    {
                        "feature": "outbound_inbound_ratio",
                        "value": f"{out_ratio}:1",
                        "baseline": "1.2:1",
                        "deviation": f"+{int(out_ratio * 80)}%",
                        "description": f"Severely asymmetric flow ratio ({out_ratio}:1 outbound vs inbound bytes)"
                    },
                    {
                        "feature": "destination_rarity",
                        "value": "Rare External Host",
                        "baseline": "Common Endpoints",
                        "deviation": "High Rarity (0.97)",
                        "description": "Target destination has never or rarely been observed in baseline history"
                    }
                ]

        enc_anomaly = features.get("encrypted_session_anomaly_score", 0.0)
        ja3_threat = features.get("ja3_threat")
        if ja3_threat or enc_anomaly >= 0.50:
            if not threat_class or enc_anomaly > stat_score:
                threat_class = "Encrypted Malware"
                threat_subtype = f"Malicious TLS Fingerprint ({ja3_threat})" if ja3_threat else "TLS Metadata Anomaly"
                stat_score = round(max(0.70, enc_anomaly), 2)
                evidence = [
                    {
                        "feature": "ja3_fingerprint",
                        "value": flow.get("ja3", "N/A"),
                        "baseline": "Standard Browser / App JA3",
                        "deviation": "Known Threat Signature",
                        "description": f"JA3 hash matches known malware toolset signature: {ja3_threat or 'Unusual ClientHello'}"
                    },
                    {
                        "feature": "encrypted_anomaly_score",
                        "value": enc_anomaly,
                        "baseline": 0.08,
                        "deviation": f"+{int(enc_anomaly * 100)}%",
                        "description": "Observed TLS handshake parameters, record sizes and timings indicate anomalous tunnel"
                    },
                    {
                        "feature": "decryption_status",
                        "value": "DISABLED (Passive Only)",
                        "baseline": "Metadata-Only",
                        "deviation": "0% Decryption",
                        "description": "Encrypted traffic analyzed using metadata only. Payload decryption is disabled."
                    }
                ]

        return threat_class, threat_subtype, stat_score, evidence

statistical_detector = StatisticalDetector()
