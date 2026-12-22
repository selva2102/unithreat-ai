from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime

class FlowRecord(BaseModel):
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    flow_id: Optional[str] = None
    src_ip: str
    dst_ip: str
    src_port: int = 0
    dst_port: int = 0
    protocol: str = "TCP"
    packets: int = 1
    bytes: int = 64
    duration_ms: float = 10.0
    tcp_flags: Optional[str] = None
    tls_version: Optional[str] = None
    ja3: Optional[str] = None
    ja4: Optional[str] = None
    sni: Optional[str] = None
    dns_query: Optional[str] = None
    dns_qtype: Optional[str] = None
    dns_rcode: Optional[str] = None
    direction: str = "observed"
    label: Optional[str] = None
