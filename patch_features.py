import os

def w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Wrote: {path}")

ngram_code = """import math
import re
from collections import Counter
from backend.features.entropy import calculate_character_entropy

COMMON_BIGRAMS = {
    'th': 3.56, 'he': 3.07, 'in': 2.43, 'er': 2.05, 'an': 1.99, 're': 1.85, 'on': 1.76, 'at': 1.49,
    'en': 1.45, 'nd': 1.35, 'ti': 1.34, 'es': 1.34, 'or': 1.28, 'te': 1.20, 'of': 1.17, 'ed': 1.17,
    'is': 1.13, 'it': 1.12, 'al': 1.09, 'ar': 1.07, 'st': 1.05, 'to': 1.05, 'nt': 1.04, 'ng': 0.95,
    'se': 0.93, 'ha': 0.93, 'as': 0.87, 'ou': 0.87, 'io': 0.83, 'le': 0.83, 've': 0.83, 'co': 1.80,
    'om': 1.50, 'ne': 1.20, 'et': 1.10, 'ap': 0.90, 'am': 0.90, 'go': 1.10, 'og': 0.90, 'mi': 0.90,
    'ic': 1.20, 'ro': 1.00, 'so': 1.00, 'ft': 0.80, 'ww': 1.50, 'ws': 0.80, 'sv': 0.60
}

def analyze_domain(domain: str) -> dict:
    if not domain or not isinstance(domain, str) or str(domain).lower() in ('nan', 'none', ''):
        return {
            'query_length': 0, 'label_count': 0, 'subdomain_depth': 0,
            'digit_ratio': 0.0, 'unique_character_ratio': 0.0,
            'ngram_score': 0.5, 'character_entropy': 0.0, 'dga_score': 0.0, 'dns_tunnel_score': 0.0
        }
    
    clean_domain = str(domain).lower().strip().rstrip('.')
    labels = clean_domain.split('.')
    main_label = labels[0] if labels else clean_domain
    
    length = len(clean_domain)
    label_count = len(labels)
    subdomain_depth = max(0, label_count - 2)
    
    digits = sum(1 for c in clean_domain if c.isdigit())
    digit_ratio = round(digits / max(1, length), 3)
    
    unique_chars = len(set(clean_domain))
    unique_char_ratio = round(unique_chars / max(1, length), 3)
    
    if len(main_label) >= 2:
        bigram_scores = []
        for i in range(len(main_label) - 1):
            bg = main_label[i:i+2]
            score = COMMON_BIGRAMS.get(bg, 0.01)
            bigram_scores.append(score)
        avg_bigram = sum(bigram_scores) / len(bigram_scores)
        ngram_score = min(1.0, max(0.0, avg_bigram / 2.5))
    else:
        ngram_score = 0.5
        
    char_entropy = calculate_character_entropy(main_label)
    
    dga_indicators = 0.0
    if char_entropy > 3.6:
        dga_indicators += 0.35 * min(1.0, (char_entropy - 3.6) / 1.2)
    if digit_ratio > 0.15:
        dga_indicators += 0.25 * min(1.0, digit_ratio / 0.4)
    if ngram_score < 0.25:
        dga_indicators += 0.25 * (1.0 - (ngram_score / 0.25))
    if len(main_label) > 16:
        dga_indicators += 0.15 * min(1.0, (len(main_label) - 16) / 15)
        
    dga_score = round(min(1.0, max(0.0, dga_indicators)), 3)
    
    tunnel_score = 0.0
    if length > 40:
        tunnel_score += 0.40 * min(1.0, (length - 40) / 45)
    if subdomain_depth >= 2:
        tunnel_score += 0.25 * min(1.0, subdomain_depth / 4)
    if char_entropy > 4.0:
        tunnel_score += 0.20
    if re.search(r'([0-9a-f]{16,}|[0-9a-z]{24,})', main_label):
        tunnel_score += 0.15
        
    dns_tunnel_score = round(min(1.0, max(0.0, tunnel_score)), 3)
    
    return {
        'query_length': length,
        'label_count': label_count,
        'subdomain_depth': subdomain_depth,
        'digit_ratio': digit_ratio,
        'unique_character_ratio': unique_char_ratio,
        'ngram_score': round(ngram_score, 3),
        'character_entropy': char_entropy,
        'dga_score': dga_score,
        'dns_tunnel_score': dns_tunnel_score
    }
"""
w("backend/features/ngram.py", ngram_code)

extractor_code = """import time
import numpy as np
from typing import Dict, Any, Tuple
from backend.features.entropy import calculate_shannon_entropy, calculate_character_entropy
from backend.features.ngram import analyze_domain
from backend.features.periodicity import calculate_periodicity_metrics
from backend.features.fanout import calculate_scan_metrics
from backend.features.exfil import calculate_exfiltration_metrics
from backend.streaming.state_manager import state_manager

FEATURE_NAMES = [
    'packets',
    'bytes',
    'duration_ms',
    'syn_rate',
    'syn_ack_ratio',
    'source_ip_entropy',
    'destination_ip_entropy',
    'port_entropy',
    'destination_concentration',
    'mean_interarrival',
    'std_interarrival',
    'periodicity_score',
    'query_length',
    'digit_ratio',
    'ngram_score',
    'dga_score',
    'dns_tunnel_score',
    'fanout_rate',
    'horizontal_scan_score',
    'vertical_scan_score',
    'outbound_inbound_ratio',
    'exfiltration_score',
    'packet_size_mean',
    'packet_size_std',
    'encrypted_session_anomaly_score'
]

KNOWN_SUSPICIOUS_JA3 = {
    '6734f37431670b3ab4292b8f60f29984': 'TrickBot/Emotet',
    'e7d705a3286e19ea42f587b344ee6865': 'Metasploit Meterpreter',
    'a0e9f5d64349fb13191bc781f81f42e1': 'Cobalt Strike',
    '51c64c77e60f3980eea90869b68c58a8': 'Dridex Trojan',
    '3b5074b1b082e6e60ec96b881e3b0001': 'AsyncRAT'
}

def clean_val(v, default=""):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return default
    return v

class FeatureEngine:
    def __init__(self):
        pass

    def extract(self, flow: dict, current_time: float = None) -> Tuple[Dict[str, Any], np.ndarray]:
        now = current_time or time.time()
        src_ip = str(clean_val(flow.get('src_ip'), '0.0.0.0'))
        dst_ip = str(clean_val(flow.get('dst_ip'), '0.0.0.0'))
        try:
            src_port = int(clean_val(flow.get('src_port'), 0))
        except (ValueError, TypeError):
            src_port = 0
        try:
            dst_port = int(clean_val(flow.get('dst_port'), 0))
        except (ValueError, TypeError):
            dst_port = 0
            
        protocol = str(clean_val(flow.get('protocol'), 'TCP'))
        try:
            packets = max(1, int(clean_val(flow.get('packets'), 1)))
        except (ValueError, TypeError):
            packets = 1
        try:
            bytes_count = max(0, int(clean_val(flow.get('bytes'), 64)))
        except (ValueError, TypeError):
            bytes_count = 64
        try:
            duration_ms = max(1.0, float(clean_val(flow.get('duration_ms'), 10.0)))
        except (ValueError, TypeError):
            duration_ms = 10.0
            
        tcp_flags = str(clean_val(flow.get('tcp_flags'), ''))
        
        state_info = state_manager.update_flow(flow, now)
        src_s = state_info['src_state']
        dst_s = state_info['dst_state']
        beacon_s = state_info['beacon_state']
        
        dur_src = max(1.0, now - src_s['first_seen'])
        syn_rate = round(src_s['syn_count'] / dur_src, 2)
        syn_ack_ratio = round(dst_s['syn_count'] / max(1, dst_s['ack_count']), 2)
        
        recent_dsts = [ip for ip, ts in src_s['dst_ips'] if now - ts <= 10.0]
        recent_ports = [p for p, ts in src_s['dst_ports'] if now - ts <= 10.0]
        
        src_entropy = calculate_shannon_entropy(recent_dsts) if len(recent_dsts) > 1 else 0.5
        dst_entropy = calculate_shannon_entropy([ip for ip, ts in dst_s['src_ips'] if now - ts <= 10.0]) if len(dst_s['src_ips']) > 1 else 0.5
        port_entropy = calculate_shannon_entropy(recent_ports) if len(recent_ports) > 1 else 0.5
        
        top_dst_count = recent_dsts.count(dst_ip) if recent_dsts else 1
        dst_concentration = round(top_dst_count / max(1, len(recent_dsts)), 3) if recent_dsts else 0.5
        
        b_timestamps = list(beacon_s['timestamps'])
        period_metrics = calculate_periodicity_metrics(b_timestamps)
        
        dns_query = str(clean_val(flow.get('dns_query') or flow.get('sni'), ''))
        dns_metrics = analyze_domain(dns_query)
        
        unique_dsts = len(set(recent_dsts))
        unique_ports = len(set(recent_ports))
        scan_metrics = calculate_scan_metrics(unique_dsts, unique_ports, len(recent_dsts), window_sec=min(10.0, dur_src))
        
        inbound_est = max(100, bytes_count // 10)
        is_rare = dst_ip.startswith(('198.51.', '203.0.', '192.0.2.')) or dst_concentration < 0.15
        exfil_metrics = calculate_exfiltration_metrics(bytes_count, inbound_est, duration_ms, is_rare_dest=is_rare)
        
        ja3_raw = clean_val(flow.get('ja3'), '')
        ja3 = str(ja3_raw) if ja3_raw else ''
        ja3_match = KNOWN_SUSPICIOUS_JA3.get(ja3, None)
        
        packet_size_mean = round(bytes_count / max(1, packets), 2)
        packet_size_std = 15.0 if packets <= 2 else 120.0
        
        enc_anomaly_score = 0.0
        if ja3_match:
            enc_anomaly_score += 0.75
        elif ja3 and (ja3.startswith('3b50') or ja3.startswith('6734')):
            enc_anomaly_score += 0.50
        tls_ver = str(clean_val(flow.get('tls_version'), ''))
        if tls_ver in ('SSLv3', 'TLS1.0'):
            enc_anomaly_score += 0.30
        if packet_size_mean > 1200 and duration_ms > 15000:
            enc_anomaly_score += 0.20
        enc_anomaly_score = round(min(1.0, enc_anomaly_score), 3)
        
        feature_dict = {
            'packets': packets,
            'bytes': bytes_count,
            'duration_ms': duration_ms,
            'syn_rate': syn_rate,
            'syn_ack_ratio': syn_ack_ratio,
            'source_ip_entropy': src_entropy,
            'destination_ip_entropy': dst_entropy,
            'port_entropy': port_entropy,
            'destination_concentration': dst_concentration,
            'mean_interarrival': period_metrics['mean_interval'],
            'std_interarrival': period_metrics['std_interval'],
            'periodicity_score': period_metrics['periodicity_score'],
            'query_length': dns_metrics['query_length'],
            'digit_ratio': dns_metrics['digit_ratio'],
            'ngram_score': dns_metrics['ngram_score'],
            'dga_score': dns_metrics['dga_score'],
            'dns_tunnel_score': dns_metrics['dns_tunnel_score'],
            'fanout_rate': scan_metrics['fanout_rate'],
            'horizontal_scan_score': scan_metrics['horizontal_scan_score'],
            'vertical_scan_score': scan_metrics['vertical_scan_score'],
            'outbound_inbound_ratio': exfil_metrics['outbound_inbound_ratio'],
            'exfiltration_score': exfil_metrics['exfiltration_score'],
            'packet_size_mean': packet_size_mean,
            'packet_size_std': packet_size_std,
            'encrypted_session_anomaly_score': enc_anomaly_score,
            'ja3_threat': ja3_match,
            'dns_character_entropy': dns_metrics['character_entropy']
        }
        
        vector = np.array([feature_dict.get(k, 0.0) for k in FEATURE_NAMES], dtype=np.float32)
        return feature_dict, vector

feature_engine = FeatureEngine()
"""
w("backend/features/extractor.py", extractor_code)
