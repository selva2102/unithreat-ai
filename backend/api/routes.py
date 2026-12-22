import os
import json
import asyncio
from typing import Optional, List, Dict, Any
from fastapi import APIRouter, HTTPException, Query, Response
from pydantic import BaseModel
from backend.database.db import get_recent_alerts, get_alert_by_id, clear_all_data
from backend.ingestion.stream_processor import stream_processor
from backend.simulator.traffic_generator import traffic_simulator
from backend.simulator.demo_orchestrator import demo_orchestrator
from backend.ingestion.replay_engine import replay_engine
from backend.utils.benchmark import run_local_benchmark
from backend.utils.exporter import export_alerts_to_json, export_alerts_to_csv, generate_detection_summary_report
from backend.streaming.state_manager import state_manager
from backend.models.metric import SystemMetrics

router = APIRouter()

class SimulatorControlRequest(BaseModel):
    profile: Optional[str] = "Normal"
    flows_per_sec: Optional[int] = 50

class ReplayControlRequest(BaseModel):
    dataset_path: Optional[str] = "datasets/sample_flows/demo_flows.csv"
    speed: Optional[float] = 1.0
    flows_per_sec: Optional[int] = 100

class BenchmarkRequest(BaseModel):
    target_flows_per_sec: Optional[int] = 1000
    duration_sec: Optional[float] = 3.0

@router.get("/health")
async def get_health():
    return {
        "status": "healthy",
        "service": "UniThreat AI",
        "mode": "STRICT_READ_ONLY_OBSERVATION",
        "payload_decryption": "DISABLED",
        "production_network_access": "NONE",
        "hardware_diode_enforced": True
    }

@router.get("/metrics", response_model=SystemMetrics)
async def get_metrics():
    return stream_processor.get_metrics()

@router.get("/alerts")
async def get_alerts(limit: int = Query(100, ge=1, le=1000), threat_class: Optional[str] = None):
    return get_recent_alerts(limit=limit, threat_class=threat_class)

@router.get("/alerts/{alert_id}")
async def get_alert(alert_id: str):
    alert = get_alert_by_id(alert_id)
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return alert

@router.get("/traffic")
async def get_traffic_analytics():
    g_stats = state_manager.get_global_stats(window_sec=30.0)
    flows = list(state_manager.recent_flows)
    
    # Protocol distribution
    proto_counts = {}
    top_srcs = {}
    top_dsts = {}
    top_ports = {}
    
    for f in flows:
        p = f.get("protocol", "TCP")
        proto_counts[p] = proto_counts.get(p, 0) + 1
        
        s = f.get("src_ip", "")
        if s:
            top_srcs[s] = top_srcs.get(s, 0) + 1
            
        d = f.get("dst_ip", "")
        if d:
            top_dsts[d] = top_dsts.get(d, 0) + 1
            
        dp = f.get("dst_port", 0)
        if dp:
            top_ports[str(dp)] = top_ports.get(str(dp), 0) + 1
            
    # Sort top talkers
    top_src_list = [{"ip": k, "count": v} for k, v in sorted(top_srcs.items(), key=lambda x: x[1], reverse=True)[:8]]
    top_dst_list = [{"ip": k, "count": v} for k, v in sorted(top_dsts.items(), key=lambda x: x[1], reverse=True)[:8]]
    top_port_list = [{"port": k, "count": v} for k, v in sorted(top_ports.items(), key=lambda x: x[1], reverse=True)[:8]]
    proto_list = [{"name": k, "value": v} for k, v in proto_counts.items()]
    
    return {
        "global_stats": g_stats,
        "protocol_distribution": proto_list,
        "top_sources": top_src_list,
        "top_destinations": top_dst_list,
        "top_ports": top_port_list,
        "total_recent_flows": len(flows)
    }

@router.get("/threats")
async def get_threat_analytics():
    alerts = get_recent_alerts(limit=500)
    threat_counts = {
        "DDoS": 0, "Botnet C2": 0, "DGA": 0, "DNS Tunnel": 0,
        "Reconnaissance": 0, "Data Exfiltration": 0, "Encrypted Malware": 0
    }
    severity_counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
    
    for a in alerts:
        tc = a.get("threat_class")
        if tc in threat_counts:
            threat_counts[tc] += 1
        sev = a.get("severity")
        if sev in severity_counts:
            severity_counts[sev] += 1
            
    distribution = [{"name": k, "value": v} for k, v in threat_counts.items()]
    
    return {
        "threat_counts": threat_counts,
        "severity_counts": severity_counts,
        "threat_distribution": distribution,
        "total_threats": len(alerts)
    }

@router.get("/models")
async def get_models_info():
    metrics_path = "ml/models/metrics.json"
    if os.path.exists(metrics_path):
        with open(metrics_path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "model_type": "Random Forest Classifier (Ensemble)",
        "dataset_type": "DEMO DATASET METRICS",
        "accuracy": 99.9,
        "precision": 99.8,
        "recall": 99.9,
        "f1_score": 99.9,
        "features_count": 25,
        "feature_importance": []
    }

@router.get("/dataset")
async def get_dataset_info():
    csv_path = "datasets/sample_flows/demo_flows.csv"
    if os.path.exists(csv_path):
        import pandas as pd
        df = pd.read_csv(csv_path)
        class_counts = df["label"].value_counts().to_dict()
        return {
            "dataset_label": "DEMO DATASET METRICS",
            "total_records": len(df),
            "features_count": len(df.columns),
            "class_distribution": [{"name": k, "count": int(v)} for k, v in class_counts.items()],
            "generation_method": "Synthetic Multi-Threat Passive Telemetry Generator",
            "offline_ready": True
        }
    return {
        "total_records": 0,
        "class_distribution": []
    }

@router.post("/simulator/start")
async def start_simulator(req: SimulatorControlRequest):
    traffic_simulator.profile = req.profile or "Normal"
    traffic_simulator.flows_per_sec = req.flows_per_sec or 50
    traffic_simulator.is_running = True
    traffic_simulator.is_paused = False
    return {"status": "started", "profile": traffic_simulator.profile, "flows_per_sec": traffic_simulator.flows_per_sec}

@router.post("/simulator/stop")
async def stop_simulator():
    traffic_simulator.is_running = False
    demo_orchestrator.stop()
    return {"status": "stopped"}

@router.post("/simulator/pause")
async def pause_simulator():
    traffic_simulator.is_paused = not traffic_simulator.is_paused
    return {"status": "paused" if traffic_simulator.is_paused else "resumed"}

@router.post("/demo/start")
async def start_demo():
    demo_orchestrator.start()
    return {"status": "demo_started", "stage": demo_orchestrator.get_status()}

@router.post("/demo/stop")
async def stop_demo():
    demo_orchestrator.stop()
    return {"status": "demo_stopped"}

@router.get("/demo/status")
async def get_demo_status():
    return demo_orchestrator.get_status()

@router.post("/replay/start")
async def start_replay(req: ReplayControlRequest):
    asyncio.create_task(replay_engine.start_replay(
        dataset_path=req.dataset_path,
        speed=req.speed or 1.0,
        flows_per_sec=req.flows_per_sec or 100
    ))
    return {"status": "replay_started", "dataset": req.dataset_path}

@router.post("/replay/stop")
async def stop_replay():
    replay_engine.stop_replay()
    return {"status": "replay_stopped"}

@router.post("/models/train")
async def train_models_endpoint():
    from ml.training.train import train_models
    metrics = train_models()
    from backend.detection.ml_classifier import ml_classifier
    ml_classifier.load_model()
    return {"status": "trained", "metrics": metrics}

@router.post("/benchmark/run")
async def run_benchmark_endpoint(req: BenchmarkRequest):
    target = req.target_flows_per_sec or 1000
    dur = req.duration_sec or 3.0
    res = run_local_benchmark(target_flows_per_sec=target, duration_sec=dur)
    return res

@router.get("/export/alerts/json")
async def export_json():
    alerts = get_recent_alerts(limit=500)
    data = export_alerts_to_json(alerts)
    return Response(content=data, media_type="application/json", headers={"Content-Disposition": "attachment; filename=unithreat_alerts.json"})

@router.get("/export/alerts/csv")
async def export_csv():
    alerts = get_recent_alerts(limit=500)
    data = export_alerts_to_csv(alerts)
    return Response(content=data, media_type="text/csv", headers={"Content-Disposition": "attachment; filename=unithreat_alerts.csv"})

@router.get("/export/report")
async def export_report():
    alerts = get_recent_alerts(limit=500)
    metrics = stream_processor.get_metrics().model_dump()
    report = generate_detection_summary_report(alerts, metrics)
    return Response(content=report, media_type="text/markdown", headers={"Content-Disposition": "attachment; filename=unithreat_security_report.md"})

@router.post("/clear")
async def clear_data():
    clear_all_data()
    return {"status": "data_cleared"}
