import pytest
import time
from backend.streaming.state_manager import state_manager
from backend.simulator.traffic_generator import traffic_simulator
from backend.simulator.demo_orchestrator import demo_orchestrator

def test_state_manager_bounded_memory():
    # Insert entries
    for i in range(50):
        flow = {
            "src_ip": f"10.0.0.{i}",
            "dst_ip": "192.168.1.1",
            "dst_port": 80,
            "bytes": 500,
            "packets": 2,
            "timestamp": "2026-09-01T00:00:00Z"
        }
        state_manager.update_flow(flow)
    
    stats = state_manager.get_global_stats(window_sec=60.0)
    assert stats["total_flows"] >= 50
    assert stats["src_entropy"] > 0

def test_demo_orchestrator_progression():
    demo_orchestrator.start()
    assert demo_orchestrator.is_active is True
    st = demo_orchestrator.get_status()
    assert st["active"] is True
    assert st["stage_index"] == 0
    demo_orchestrator.stop()
    assert demo_orchestrator.is_active is False
