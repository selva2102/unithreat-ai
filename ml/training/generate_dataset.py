import os
import json
import random
import time
import uuid
import pandas as pd
import numpy as np
from datetime import datetime, timezone

BENIGN_DOMAINS = ["google.com", "microsoft.com", "github.com", "cloudflare.com", "amazon.com", "apple.com", "wikipedia.org", "netflix.com", "zoom.us", "slack.com"]
BENIGN_JA3 = ["771,4865-4866-4867-49195-49199-49196-49200,0-23-65281-10-11-35-16-5-13-18-51-45-43-27-17513,29-23-24,0", "771,49195-49199-49196-49200,0-11-10-35-16-23-65281,29-23-24,0"]
MALICIOUS_JA3 = [
    "6734f37431670b3ab4292b8f60f29984", # Trickbot
    "e7d705a3286e19ea42f587b344ee6865", # Metasploit
    "a0e9f5d64349fb13191bc781f81f42e1", # Cobalt Strike
    "51c64c77e60f3980eea90869b68c58a8", # Dridex
    "3b5074b1b082e6e60ec96b881e3b0001"  # AsyncRAT
]

INTERNAL_IPS = [f"10.10.{i}.{j}" for i in range(1, 4) for j in range(10, 40)]
EXTERNAL_IPS = [f"198.51.100.{i}" for i in range(1, 50)] + [f"203.0.113.{i}" for i in range(1, 50)] + [f"172.16.{i}.{j}" for i in range(1, 5) for j in range(1, 20)]

def generate_benign_flow():
    src = random.choice(INTERNAL_IPS)
    dst = random.choice(EXTERNAL_IPS)
    sport = random.randint(32768, 61000)
    proto = random.choice(["TCP", "TCP", "TCP", "UDP", "TLS", "DNS"])
    
    if proto == "DNS":
        dport = 53
        query = random.choice(BENIGN_DOMAINS)
        bytes_val = random.randint(60, 240)
        pkts = random.randint(1, 2)
        dur = round(random.uniform(5.0, 45.0), 1)
        return {
            "src_ip": src, "dst_ip": dst, "src_port": sport, "dst_port": dport,
            "protocol": "UDP", "packets": pkts, "bytes": bytes_val, "duration_ms": dur,
            "tcp_flags": None, "dns_query": query, "dns_qtype": "A", "dns_rcode": "NOERROR",
            "tls_version": None, "ja3": None, "label": "Benign"
        }
    elif proto in ("TCP", "TLS"):
        dport = random.choice([80, 443, 8080, 8443])
        pkts = random.randint(4, 35)
        bytes_val = pkts * random.randint(100, 1400)
        dur = round(random.uniform(20.0, 1500.0), 1)
        tls_ver = "TLS1.3" if dport == 443 else None
        ja3_val = random.choice(BENIGN_JA3) if dport == 443 else None
        sni_val = random.choice(BENIGN_DOMAINS) if dport == 443 else None
        flags = random.choice(["SYN,ACK", "ACK", "ACK,PSH", "ACK,FIN"])
        return {
            "src_ip": src, "dst_ip": dst, "src_port": sport, "dst_port": dport,
            "protocol": "TCP", "packets": pkts, "bytes": bytes_val, "duration_ms": dur,
            "tcp_flags": flags, "dns_query": None, "dns_qtype": None, "dns_rcode": None,
            "tls_version": tls_ver, "ja3": ja3_val, "sni": sni_val, "label": "Benign"
        }
    else:
        dport = random.randint(1024, 60000)
        pkts = random.randint(2, 10)
        bytes_val = pkts * random.randint(64, 512)
        dur = round(random.uniform(10.0, 300.0), 1)
        return {
            "src_ip": src, "dst_ip": dst, "src_port": sport, "dst_port": dport,
            "protocol": "UDP", "packets": pkts, "bytes": bytes_val, "duration_ms": dur,
            "tcp_flags": None, "dns_query": None, "dns_qtype": None, "dns_rcode": None,
            "tls_version": None, "ja3": None, "label": "Benign"
        }

def generate_syn_flood():
    src = random.choice([f"10.10.99.{i}" for i in range(1, 250)])
    dst = "10.20.1.50"
    sport = random.randint(1024, 65535)
    return {
        "src_ip": src, "dst_ip": dst, "src_port": sport, "dst_port": 80,
        "protocol": "TCP", "packets": random.randint(20, 150), "bytes": random.randint(1200, 9000),
        "duration_ms": round(random.uniform(1.0, 15.0), 1), "tcp_flags": "SYN",
        "dns_query": None, "dns_qtype": None, "dns_rcode": None,
        "tls_version": None, "ja3": None, "label": "DDoS"
    }

def generate_udp_amplification():
    src = random.choice(EXTERNAL_IPS)
    dst = "10.20.1.50"
    return {
        "src_ip": src, "dst_ip": dst, "src_port": 53, "dst_port": random.randint(1024, 65535),
        "protocol": "UDP", "packets": random.randint(300, 1200), "bytes": random.randint(400_000, 1_800_000),
        "duration_ms": round(random.uniform(5.0, 50.0), 1), "tcp_flags": None,
        "dns_query": None, "dns_qtype": None, "dns_rcode": None,
        "tls_version": None, "ja3": None, "label": "DDoS"
    }

def generate_beaconing():
    src = "10.10.1.45"
    dst = "198.51.100.88"
    sport = 49152
    dport = 443
    return {
        "src_ip": src, "dst_ip": dst, "src_port": sport, "dst_port": dport,
        "protocol": "TCP", "packets": random.randint(4, 8), "bytes": random.randint(400, 900),
        "duration_ms": round(random.uniform(120.0, 300.0), 1), "tcp_flags": "ACK,PSH",
        "dns_query": None, "dns_qtype": None, "dns_rcode": None,
        "tls_version": "TLS1.3", "ja3": "a0e9f5d64349fb13191bc781f81f42e1", "label": "Botnet C2"
    }

def generate_dga_dns():
    src = random.choice(INTERNAL_IPS)
    dst = "10.10.0.1"
    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    random_str = "".join(random.choice(chars) for _ in range(random.randint(16, 28)))
    tld = random.choice([".top", ".xyz", ".ru", ".biz", ".cc"])
    dga_domain = f"{random_str}{tld}"
    return {
        "src_ip": src, "dst_ip": dst, "src_port": random.randint(32768, 61000), "dst_port": 53,
        "protocol": "UDP", "packets": 2, "bytes": random.randint(80, 180),
        "duration_ms": round(random.uniform(10.0, 60.0), 1), "tcp_flags": None,
        "dns_query": dga_domain, "dns_qtype": "A", "dns_rcode": random.choice(["NXDOMAIN", "NXDOMAIN", "NOERROR"]),
        "tls_version": None, "ja3": None, "label": "DGA"
    }

def generate_dns_tunnel():
    src = "10.10.2.88"
    dst = "10.10.0.1"
    payload = uuid.uuid4().hex + uuid.uuid4().hex[:12]
    tunnel_domain = f"{payload}.tunnel.badactor.org"
    return {
        "src_ip": src, "dst_ip": dst, "src_port": random.randint(32768, 61000), "dst_port": 53,
        "protocol": "UDP", "packets": random.randint(4, 12), "bytes": random.randint(800, 3500),
        "duration_ms": round(random.uniform(40.0, 250.0), 1), "tcp_flags": None,
        "dns_query": tunnel_domain, "dns_qtype": "TXT", "dns_rcode": "NOERROR",
        "tls_version": None, "ja3": None, "label": "DNS Tunnel"
    }

def generate_port_scan():
    src = "10.10.5.20"
    dst = random.choice([f"10.10.5.{i}" for i in range(1, 250)])
    dport = random.choice([21, 22, 23, 25, 80, 110, 139, 443, 445, 1433, 3306, 3389, 8080])
    return {
        "src_ip": src, "dst_ip": dst, "src_port": random.randint(32768, 61000), "dst_port": dport,
        "protocol": "TCP", "packets": 2, "bytes": 128,
        "duration_ms": round(random.uniform(1.0, 10.0), 1), "tcp_flags": "SYN",
        "dns_query": None, "dns_qtype": None, "dns_rcode": None,
        "tls_version": None, "ja3": None, "label": "Reconnaissance"
    }

def generate_exfiltration():
    src = "10.10.3.15"
    dst = "203.0.113.99"
    bytes_val = random.randint(2_000_000, 15_000_000)
    pkts = bytes_val // 1300
    return {
        "src_ip": src, "dst_ip": dst, "src_port": random.randint(32768, 61000), "dst_port": 443,
        "protocol": "TCP", "packets": pkts, "bytes": bytes_val,
        "duration_ms": round(random.uniform(35000.0, 95000.0), 1), "tcp_flags": "ACK,PSH",
        "dns_query": None, "dns_qtype": None, "dns_rcode": None,
        "tls_version": "TLS1.3", "ja3": None, "label": "Data Exfiltration"
    }

def generate_encrypted_anomaly():
    src = random.choice(INTERNAL_IPS)
    dst = random.choice(EXTERNAL_IPS)
    ja3_val = random.choice(MALICIOUS_JA3)
    return {
        "src_ip": src, "dst_ip": dst, "src_port": random.randint(32768, 61000), "dst_port": 8443,
        "protocol": "TLS", "packets": random.randint(8, 25), "bytes": random.randint(2500, 18000),
        "duration_ms": round(random.uniform(500.0, 6000.0), 1), "tcp_flags": "ACK,PSH",
        "dns_query": None, "dns_qtype": None, "dns_rcode": None,
        "tls_version": "TLS1.2", "ja3": ja3_val, "sni": "cloud-api-sync.net", "label": "Encrypted Malware"
    }

def build_full_dataset(num_samples: int = 5000) -> pd.DataFrame:
    records = []
    
    # 50% Benign, 50% Attacks distributed evenly across 7 attack types
    benign_count = num_samples // 2
    attack_count_per_type = (num_samples - benign_count) // 7
    
    for _ in range(benign_count):
        records.append(generate_benign_flow())
        
    for _ in range(attack_count_per_type):
        records.append(generate_syn_flood())
        records.append(generate_udp_amplification())
        records.append(generate_beaconing())
        records.append(generate_dga_dns())
        records.append(generate_dns_tunnel())
        records.append(generate_port_scan())
        records.append(generate_exfiltration())
        records.append(generate_encrypted_anomaly())
        
    random.shuffle(records)
    
    # Assign sequential timestamps and flow IDs
    base_ts = time.time() - (len(records) * 0.1)
    for i, r in enumerate(records):
        r["flow_id"] = f"FLOW-{100000 + i}"
        r["timestamp"] = datetime.fromtimestamp(base_ts + (i * 0.1), tz=timezone.utc).isoformat()
        
    df = pd.DataFrame(records)
    return df

if __name__ == "__main__":
    os.makedirs("datasets/sample_flows", exist_ok=True)
    os.makedirs("datasets/benign", exist_ok=True)
    os.makedirs("datasets/attacks", exist_ok=True)
    
    df = build_full_dataset(4000)
    csv_path = "datasets/sample_flows/demo_flows.csv"
    json_path = "datasets/sample_flows/demo_flows.json"
    df.to_csv(csv_path, index=False)
    df.to_json(json_path, orient="records", indent=2)
    
    # Export slices for testing
    df[df["label"] == "Benign"].head(300).to_csv("datasets/benign/benign_sample.csv", index=False)
    df[df["label"] != "Benign"].head(500).to_csv("datasets/attacks/attacks_sample.csv", index=False)
    
    print(f"Generated {len(df)} flow records:")
    print(df["label"].value_counts())
