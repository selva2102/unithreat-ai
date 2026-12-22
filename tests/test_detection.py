import pytest
from backend.models.flow import FlowRecord
from backend.detection.statistical import statistical_detector
from backend.detection.ml_classifier import ml_classifier
from backend.detection.anomaly_detector import anomaly_detector
from backend.detection.hybrid_detector import hybrid_detector

def test_hybrid_detection_ddos():
    flow = FlowRecord(
        src_ip="192.168.1.50",
        dst_ip="10.0.0.1",
        src_port=44123,
        dst_port=80,
        protocol="TCP",
        packets=5000,
        bytes=200000,
        tcp_flags="SYN"
    )
    alert = hybrid_detector.evaluate_flow(flow)
    assert alert is not None
    assert alert.threat_class == "DDoS"
    assert alert.severity in ["MEDIUM", "HIGH", "CRITICAL"]
    assert alert.confidence >= 0.30
    assert alert.read_only is True

def test_hybrid_detection_dga():
    flow = FlowRecord(
        src_ip="10.10.1.25",
        dst_ip="8.8.8.8",
        src_port=53123,
        dst_port=53,
        protocol="UDP",
        dns_query="xj3k92jd8s8a7sd9bzx184.org",
        dns_qtype="A"
    )
    alert = hybrid_detector.evaluate_flow(flow)
    assert alert is not None
    assert alert.threat_class == "DGA"
    assert len(alert.supporting_evidence) > 0

def test_hybrid_detection_benign():
    flow = FlowRecord(
        src_ip="10.10.1.45",
        dst_ip="142.250.190.46",
        src_port=51234,
        dst_port=443,
        protocol="TCP",
        packets=15,
        bytes=4200,
        tls_version="TLS 1.3",
        sni="www.google.com"
    )
    alert = hybrid_detector.evaluate_flow(flow)
    if alert:
        assert alert.threat_class == "Benign" or alert.confidence < 0.50
