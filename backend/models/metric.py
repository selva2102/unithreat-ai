from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional
from datetime import datetime

class SystemMetrics(BaseModel):
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    flows_received: int = 0
    flows_processed: int = 0
    flows_dropped: int = 0
    alerts_generated: int = 0
    current_flows_per_sec: float = 0.0
    current_packets_per_sec: float = 0.0
    current_bandwidth_mbps: float = 0.0
    active_sources: int = 0
    active_destinations: int = 0
    threats_detected: int = 0
    critical_alerts: int = 0
    avg_latency_ms: float = 0.0
    p95_latency_ms: float = 0.0
    p99_latency_ms: float = 0.0
    queue_depth: int = 0
    cpu_percent: float = 0.0
    memory_mb: float = 0.0
    read_only_mode: bool = True
    payload_decryption: str = "DISABLED"
    production_network_access: str = "NONE"

class ThreatSummary(BaseModel):
    ddos_count: int = 0
    botnet_count: int = 0
    dga_count: int = 0
    dns_tunnel_count: int = 0
    encrypted_malware_count: int = 0
    recon_count: int = 0
    exfil_count: int = 0
