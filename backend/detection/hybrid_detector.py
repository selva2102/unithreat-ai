# 1. Update hybrid_detector.py
import time
import uuid
import numpy as np
from typing import Dict, Any, Optional
from backend.detection.statistical import statistical_detector
from backend.detection.ml_classifier import ml_classifier
from backend.detection.anomaly_detector import anomaly_detector
from backend.detection.explainability import explainability_engine
from backend.features.extractor import feature_engine
from backend.models.alert import Alert, SupportingEvidence
from backend.models.flow import FlowRecord
from backend.config import CONFIG

SEVERITY_THRESHOLDS = {
    "CRITICAL": 0.85,
    "HIGH": 0.60,
    "MEDIUM": 0.30,
    "LOW": 0.00
}

class HybridDetector:
    def __init__(self):
        self.weights = CONFIG.get("detection", {}).get("weights", {
            "ml_score": 0.40,
            "statistical_score": 0.30,
            "behavioral_score": 0.20,
            "reputation_or_rarity_score": 0.10
        })

    def evaluate_flow(self, flow: FlowRecord) -> Optional[Alert]:
        start_time = time.time()
        flow_dict = flow.model_dump()
        feat_dict, feat_vector = feature_engine.extract(flow_dict)
        return self.evaluate(flow_dict, feat_dict, feat_vector, start_time)

    def evaluate(self, flow: dict, features: dict, feature_vector: np.ndarray, start_time: float) -> Optional[Alert]:
        stat_threat, stat_subtype, stat_score, evidence = statistical_detector.detect(flow, features)
        ml_class, ml_prob, class_probs = ml_classifier.predict(feature_vector)
        anomaly_score = anomaly_detector.score(feature_vector)
        
        is_rare = features.get("destination_rarity", 0.1) > 0.5 or features.get("ja3_threat") is not None
        rarity_score = 0.90 if is_rare else 0.10
        behavioral_score = max(
            features.get("periodicity_score", 0.0),
            features.get("horizontal_scan_score", 0.0),
            features.get("vertical_scan_score", 0.0),
            features.get("exfiltration_score", 0.0)
        )
        
        ml_weight = self.weights.get("ml_score", 0.40)
        stat_weight = self.weights.get("statistical_score", 0.30)
        beh_weight = self.weights.get("behavioral_score", 0.20)
        rar_weight = self.weights.get("reputation_or_rarity_score", 0.10)
        
        ml_effective = ml_prob if ml_class != "Benign" else (1.0 - ml_prob) * 0.5
        
        final_score = (
            (ml_weight * ml_effective) +
            (stat_weight * stat_score) +
            (beh_weight * behavioral_score) +
            (rar_weight * rarity_score)
        )
        final_score = float(round(min(1.0, max(0.0, final_score)), 3))
        
        final_threat = stat_threat or (ml_class if ml_class != "Benign" and ml_prob > 0.60 else None)
        
        if not final_threat or final_score < 0.30:
            return None
            
        subtype_map = {
            "DDoS": stat_subtype or "Volumetric Flood",
            "Botnet C2": stat_subtype or "C2 Beaconing",
            "DGA": stat_subtype or "DGA Query",
            "DNS Tunnel": stat_subtype or "Tunneling Flow",
            "Reconnaissance": stat_subtype or "Port Sweep",
            "Data Exfiltration": stat_subtype or "Outbound Leak",
            "Encrypted Malware": stat_subtype or "Suspicious TLS Fingerprint"
        }
        final_subtype = subtype_map.get(final_threat, "Generic Threat")
        
        if final_score >= 0.85:
            severity = "CRITICAL"
        elif final_score >= 0.60:
            severity = "HIGH"
        elif final_score >= 0.30:
            severity = "MEDIUM"
        else:
            severity = "LOW"
            
        end_time = time.time()
        latency_ms = round((end_time - start_time) * 1000.0, 2)
        
        explanation = explainability_engine.build_explanation(
            threat_class=final_threat,
            threat_subtype=final_subtype,
            confidence=final_score,
            evidence_list=evidence,
            ml_score=ml_effective
        )
        
        supp_ev = [SupportingEvidence(**e) for e in evidence]
        if ml_effective > 0.3:
            supp_ev.append(SupportingEvidence(
                feature="ml_ensemble_prob",
                value=round(ml_effective, 3),
                baseline=0.05,
                deviation=f"+{int(ml_effective * 100)}%",
                description=f"Supervised ML classifier detected {final_threat} probability {round(ml_effective, 2)}"
            ))
        if anomaly_score > 0.4:
            supp_ev.append(SupportingEvidence(
                feature="isolation_forest_anomaly",
                value=anomaly_score,
                baseline=0.10,
                deviation=f"+{int(anomaly_score * 100)}%",
                description=f"Unsupervised Isolation Forest detected multi-dimensional outlier (anomaly score {anomaly_score})"
            ))
            
        ts_now = flow.get("timestamp") or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        alert_id = f"ALT-{time.strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"
        
        alert = Alert(
            alert_id=alert_id,
            timestamp=ts_now,
            flow_id=flow.get("flow_id"),
            src_ip=flow.get("src_ip", "0.0.0.0"),
            dst_ip=flow.get("dst_ip", "0.0.0.0"),
            src_port=flow.get("src_port"),
            dst_port=flow.get("dst_port"),
            protocol=flow.get("protocol", "TCP"),
            threat_class=final_threat,
            threat_subtype=final_subtype,
            severity=severity,
            confidence=final_score,
            supporting_evidence=supp_ev,
            model="Hybrid RF + Statistical",
            detection_latency_ms=latency_ms,
            read_only=True,
            explanation=explanation
        )
        return alert

hybrid_detector = HybridDetector()
