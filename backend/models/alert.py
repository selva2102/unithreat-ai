from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class SupportingEvidence(BaseModel):
    feature: str
    value: Any
    baseline: Optional[Any] = None
    deviation: Optional[str] = None
    description: Optional[str] = None

class Alert(BaseModel):
    alert_id: str
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")
    flow_id: Optional[str] = None
    src_ip: str
    dst_ip: str
    src_port: Optional[int] = None
    dst_port: Optional[int] = None
    protocol: Optional[str] = "TCP"
    threat_class: str
    threat_subtype: str
    severity: str
    confidence: float
    supporting_evidence: List[SupportingEvidence] = []
    model: str = "Hybrid RF + Statistical"
    detection_latency_ms: float = 0.0
    read_only: bool = True
    explanation: Optional[str] = None
