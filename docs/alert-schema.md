# UniThreat AI — Standardized Alert Schema

Every security incident emitted by UniThreat AI adheres to the strict JSON schema:

```json
{
  "alert_id": "ALT-20260901-A4F92B",
  "timestamp": "2026-09-01T00:15:30.120Z",
  "flow_id": "FLW-92813",
  "src_ip": "10.10.5.20",
  "dst_ip": "10.10.5.100",
  "src_port": 54210,
  "dst_port": 445,
  "protocol": "TCP",
  "threat_class": "Reconnaissance",
  "threat_subtype": "Vertical Port Scan",
  "severity": "HIGH",
  "confidence": 0.82,
  "supporting_evidence": [
    {
      "feature": "vertical_scan_score",
      "value": 0.85,
      "baseline": 0.05,
      "deviation": "+80%",
      "description": "Probing multiple destination ports on single target host"
    },
    {
      "feature": "fanout_rate",
      "value": 18.5,
      "baseline": 1.2,
      "deviation": "+17.3/s",
      "description": "Rapid connection attempt velocity"
    }
  ],
  "model": "Hybrid RF + Statistical",
  "detection_latency_ms": 1.45,
  "read_only": true,
  "explanation": "UniThreat AI flagged this flow as Reconnaissance (Vertical Port Scan) with 82% confidence..."
}
```
