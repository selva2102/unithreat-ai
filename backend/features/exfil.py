def calculate_exfiltration_metrics(outbound_bytes: int, inbound_bytes: int, duration_ms: float, is_rare_dest: bool = False) -> dict:
    ratio = outbound_bytes / max(100, inbound_bytes)
    
    score = 0.0
    if outbound_bytes > 500000:
        score += 0.35 * min(1.0, (outbound_bytes - 500000) / 5000000)
    if ratio > 10.0:
        score += 0.30 * min(1.0, (ratio - 10.0) / 40.0)
    if duration_ms > 30000:
        score += 0.15
    if is_rare_dest:
        score += 0.20
        
    return {
        'outbound_bytes': outbound_bytes,
        'inbound_bytes': inbound_bytes,
        'outbound_inbound_ratio': round(ratio, 2),
        'destination_rarity': 0.95 if is_rare_dest else 0.10,
        'long_session_score': round(min(1.0, duration_ms / 60000), 2),
        'exfiltration_score': round(min(1.0, max(0.0, score)), 3)
    }
