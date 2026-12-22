import sqlite3
import json
import os
from typing import List, Dict, Any, Optional
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "unithreat.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS flows (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        flow_id TEXT,
        src_ip TEXT,
        dst_ip TEXT,
        src_port INTEGER,
        dst_port INTEGER,
        protocol TEXT,
        packets INTEGER,
        bytes INTEGER,
        duration_ms REAL,
        tcp_flags TEXT,
        tls_version TEXT,
        ja3 TEXT,
        ja4 TEXT,
        sni TEXT,
        dns_query TEXT,
        dns_qtype TEXT,
        dns_rcode TEXT,
        direction TEXT,
        label TEXT
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alerts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        alert_id TEXT UNIQUE,
        timestamp TEXT,
        flow_id TEXT,
        src_ip TEXT,
        dst_ip TEXT,
        src_port INTEGER,
        dst_port INTEGER,
        protocol TEXT,
        threat_class TEXT,
        threat_subtype TEXT,
        severity TEXT,
        confidence REAL,
        supporting_evidence TEXT,
        model TEXT,
        detection_latency_ms REAL,
        read_only INTEGER DEFAULT 1,
        explanation TEXT
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS features (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        flow_id TEXT,
        timestamp TEXT,
        feature_data TEXT
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS model_runs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        model_name TEXT,
        accuracy REAL,
        precision REAL,
        recall REAL,
        f1_score REAL,
        features_json TEXT,
        metrics_json TEXT
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS system_metrics (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        flows_processed INTEGER,
        alerts_generated INTEGER,
        flows_per_sec REAL,
        avg_latency_ms REAL,
        p95_latency_ms REAL,
        cpu_percent REAL,
        memory_mb REAL
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS replay_sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT UNIQUE,
        started_at TEXT,
        ended_at TEXT,
        dataset_name TEXT,
        flows_replayed INTEGER,
        alerts_triggered INTEGER,
        status TEXT
    )
    """)
    
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_alerts_ts ON alerts(timestamp)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_alerts_threat ON alerts(threat_class)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_flows_ts ON flows(timestamp)")
    
    conn.commit()
    conn.close()

# Auto-initialize on import
init_db()

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def save_flow(flow_dict: Dict[str, Any]):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO flows (
        timestamp, flow_id, src_ip, dst_ip, src_port, dst_port,
        protocol, packets, bytes, duration_ms, tcp_flags,
        tls_version, ja3, ja4, sni, dns_query, dns_qtype, dns_rcode, direction, label
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        flow_dict.get("timestamp"), flow_dict.get("flow_id"), flow_dict.get("src_ip"), flow_dict.get("dst_ip"),
        flow_dict.get("src_port", 0), flow_dict.get("dst_port", 0), flow_dict.get("protocol", "TCP"),
        flow_dict.get("packets", 1), flow_dict.get("bytes", 64), flow_dict.get("duration_ms", 10.0),
        flow_dict.get("tcp_flags"), flow_dict.get("tls_version"), flow_dict.get("ja3"),
        flow_dict.get("ja4"), flow_dict.get("sni"), flow_dict.get("dns_query"),
        flow_dict.get("dns_qtype"), flow_dict.get("dns_rcode"), flow_dict.get("direction", "observed"),
        flow_dict.get("label")
    ))
    conn.commit()
    conn.close()

def save_alert(alert_dict: Dict[str, Any]):
    conn = get_db_connection()
    cursor = conn.cursor()
    ev_json = json.dumps(alert_dict.get("supporting_evidence", []))
    cursor.execute("""
    INSERT OR REPLACE INTO alerts (
        alert_id, timestamp, flow_id, src_ip, dst_ip, src_port, dst_port,
        protocol, threat_class, threat_subtype, severity, confidence,
        supporting_evidence, model, detection_latency_ms, read_only, explanation
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        alert_dict.get("alert_id"), alert_dict.get("timestamp"), alert_dict.get("flow_id"),
        alert_dict.get("src_ip"), alert_dict.get("dst_ip"), alert_dict.get("src_port"),
        alert_dict.get("dst_port"), alert_dict.get("protocol"), alert_dict.get("threat_class"),
        alert_dict.get("threat_subtype"), alert_dict.get("severity"), alert_dict.get("confidence"),
        ev_json, alert_dict.get("model"), alert_dict.get("detection_latency_ms"),
        1 if alert_dict.get("read_only", True) else 0, alert_dict.get("explanation")
    ))
    conn.commit()
    conn.close()

def get_recent_alerts(limit: int = 100, threat_class: Optional[str] = None) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    if threat_class:
        cursor.execute("""
        SELECT * FROM alerts WHERE threat_class = ? ORDER BY id DESC LIMIT ?
        """, (threat_class, limit))
    else:
        cursor.execute("""
        SELECT * FROM alerts ORDER BY id DESC LIMIT ?
        """, (limit,))
    rows = cursor.fetchall()
    results = []
    for r in rows:
        d = dict(r)
        if d.get("supporting_evidence"):
            try:
                d["supporting_evidence"] = json.loads(d["supporting_evidence"])
            except Exception:
                d["supporting_evidence"] = []
        d["read_only"] = bool(d.get("read_only", 1))
        results.append(d)
    conn.close()
    return results

def get_alert_by_id(alert_id: str) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM alerts WHERE alert_id = ?", (alert_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        d = dict(row)
        if d.get("supporting_evidence"):
            try:
                d["supporting_evidence"] = json.loads(d["supporting_evidence"])
            except Exception:
                d["supporting_evidence"] = []
        d["read_only"] = bool(d.get("read_only", 1))
        return d
    return None

def clear_all_data():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM flows")
    cursor.execute("DELETE FROM alerts")
    cursor.execute("DELETE FROM features")
    cursor.execute("DELETE FROM system_metrics")
    conn.commit()
    conn.close()
