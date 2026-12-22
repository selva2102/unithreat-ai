def calculate_scan_metrics(unique_dst_ips: int, unique_dst_ports: int, total_flows: int, window_sec: float) -> dict:
    window_sec = max(1.0, window_sec)
    fanout_rate = round(total_flows / window_sec, 2)
    
    horizontal_score = 0.0
    if unique_dst_ips >= 5:
        horizontal_score = min(1.0, (unique_dst_ips - 4) / 25.0)
        
    vertical_score = 0.0
    if unique_dst_ports >= 5:
        ports_per_host = unique_dst_ports / max(1, unique_dst_ips)
        if ports_per_host >= 4:
            vertical_score = min(1.0, (ports_per_host - 3) / 20.0)
            
    return {
        'unique_destinations': unique_dst_ips,
        'unique_ports': unique_dst_ports,
        'fanout_rate': fanout_rate,
        'horizontal_scan_score': round(horizontal_score, 3),
        'vertical_scan_score': round(vertical_score, 3)
    }
