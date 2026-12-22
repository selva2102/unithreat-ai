import time
import psutil
import numpy as np
from typing import Dict, Any
from backend.features.extractor import feature_engine
from backend.detection.hybrid_detector import hybrid_detector
from ml.training.generate_dataset import generate_syn_flood, generate_benign_flow, generate_beaconing, generate_dga_dns

def run_local_benchmark(target_flows_per_sec: int = 1000, duration_sec: float = 3.0) -> Dict[str, Any]:
    """Measures actual real-time execution throughput and latency metrics."""
    total_target = int(target_flows_per_sec * duration_sec)
    
    # Pre-generate diverse flows
    flows = []
    for _ in range(total_target):
        r = np.random.random()
        if r < 0.4:
            flows.append(generate_benign_flow())
        elif r < 0.6:
            flows.append(generate_syn_flood())
        elif r < 0.8:
            flows.append(generate_beaconing())
        else:
            flows.append(generate_dga_dns())
            
    latencies = []
    alerts_count = 0
    
    cpu_before = psutil.cpu_percent(interval=None)
    mem_before = psutil.Process().memory_info().rss / (1024 * 1024)
    
    t_start = time.perf_counter()
    for flow in flows:
        f_start = time.perf_counter()
        feats, vec = feature_engine.extract(flow, current_time=f_start)
        alert = hybrid_detector.evaluate(flow, feats, vec, start_time=f_start)
        f_end = time.perf_counter()
        
        lat_ms = (f_end - f_start) * 1000.0
        latencies.append(lat_ms)
        if alert:
            alerts_count += 1
            
    t_total = time.perf_counter() - t_start
    observed_fps = round(len(flows) / max(0.001, t_total), 1)
    
    cpu_after = psutil.cpu_percent(interval=None)
    mem_after = psutil.Process().memory_info().rss / (1024 * 1024)
    
    avg_lat = round(float(np.mean(latencies)), 2)
    p95_lat = round(float(np.percentile(latencies, 95)), 2)
    p99_lat = round(float(np.percentile(latencies, 99)), 2)
    
    status = "PASS" if observed_fps >= target_flows_per_sec * 0.75 else "DEGRADED"
    
    return {
        "target_flows_per_sec": target_flows_per_sec,
        "observed_flows_per_sec": observed_fps,
        "total_flows_benchmarked": len(flows),
        "duration_sec": round(t_total, 2),
        "avg_latency_ms": avg_lat,
        "p95_latency_ms": p95_lat,
        "p99_latency_ms": p99_lat,
        "alerts_triggered": alerts_count,
        "cpu_percent": round(max(cpu_before, cpu_after), 1),
        "memory_mb": round(mem_after, 1),
        "status": status,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    }
