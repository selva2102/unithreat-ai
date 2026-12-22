import pytest
from backend.models.alert import Alert
from backend.models.flow import FlowRecord

def test_enclave_safety_invariants():
    # 1. Alert schema enforce read_only
    alert = Alert(
        alert_id="ALT-TEST-001",
        src_ip="1.2.3.4",
        dst_ip="5.6.7.8",
        threat_class="DDoS",
        threat_subtype="SYN Flood",
        severity="CRITICAL",
        confidence=0.99
    )
    assert alert.read_only is True

    # 2. Flow direction is strictly observed
    flow = FlowRecord(
        src_ip="10.0.0.5",
        dst_ip="10.0.0.1",
        src_port=1234,
        dst_port=80,
        protocol="TCP"
    )
    assert flow.direction == "observed"
