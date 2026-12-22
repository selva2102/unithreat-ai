import json
import csv
import io
from typing import List, Dict, Any

def export_alerts_to_json(alerts: List[dict]) -> str:
    return json.dumps(alerts, indent=2)

def export_alerts_to_csv(alerts: List[dict]) -> str:
    output = io.StringIO()
    fields = [
        "alert_id", "timestamp", "threat_class", "threat_subtype", "severity",
        "confidence", "src_ip", "dst_ip", "src_port", "dst_port", "protocol",
        "detection_latency_ms", "model"
    ]
    writer = csv.DictWriter(output, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    for a in alerts:
        writer.writerow(a)
    return output.getvalue()

def generate_detection_summary_report(alerts: List[dict], metrics: dict) -> str:
    threat_counts = {}
    severity_counts = {}
    for a in alerts:
        tc = a.get("threat_class", "Unknown")
        sev = a.get("severity", "LOW")
        threat_counts[tc] = threat_counts.get(tc, 0) + 1
        severity_counts[sev] = severity_counts.get(sev, 0) + 1
        
    lines = [
        "# UniThreat AI — Security Detection & Threat Summary Report",
        f"Generated: {metrics.get('timestamp', '')}",
        "Security Mode: STRICT READ-ONLY OBSERVATION (Data Diode / Passive Mirror)",
        "Payload Decryption: DISABLED",
        "Production Return Path: NONE",
        "",
        "## Executive Summary",
        f"- Total Flows Processed: {metrics.get('flows_processed', 0):,}",
        f"- Total Threats Flagged: {len(alerts):,}",
        f"- Critical Threat Incidents: {severity_counts.get('CRITICAL', 0)}",
        f"- Mean Detection Latency: {metrics.get('avg_latency_ms', 0)} ms",
        "",
        "## Threat Breakdown by Category",
    ]
    for tc, count in threat_counts.items():
        lines.append(f"- **{tc}**: {count} occurrences")
        
    lines.append("")
    lines.append("## Severity Breakdown")
    for sev, count in severity_counts.items():
        lines.append(f"- {sev}: {count}")
        
    return "\n".join(lines)
