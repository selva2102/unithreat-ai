import asyncio
import time
from typing import Dict, Any, Optional

DEMO_STAGES = [
    {"name": "Normal Baseline Traffic", "duration_sec": 20, "profile": "Normal", "description": "Passively observing standard benign network traffic and DNS lookups."},
    {"name": "Volumetric SYN Flood Attack", "duration_sec": 20, "profile": "DDoS", "description": "Massive rate increase of TCP SYN packets targeting internal web gateway."},
    {"name": "Botnet C2 Beaconing Activity", "duration_sec": 20, "profile": "Botnet Beacon", "description": "Compromised host establishing periodic ~30s heartbeat beacon to external C2."},
    {"name": "DGA Domain Generation Algorithm", "duration_sec": 20, "profile": "DGA DNS", "description": "High-entropy pseudo-random domain queries observable in DNS metadata."},
    {"name": "DNS Data Exfiltration Tunnelling", "duration_sec": 20, "profile": "DNS Tunnel", "description": "Sensitive base32/hex encoded payload exfiltration via TXT records."},
    {"name": "Horizontal Reconnaissance Host Sweep", "duration_sec": 20, "profile": "Port Scan", "description": "Suspicious scanning source sweeping IP range across 10.10.5.0/24."},
    {"name": "Large-Scale Data Exfiltration", "duration_sec": 20, "profile": "Exfiltration", "description": "Workstation transferring multi-megabyte payload to rare external endpoint."},
    {"name": "Multi-Vector Mixed Attack", "duration_sec": 25, "profile": "Mixed Attack", "description": "Concurrent multi-threat scenario validating hybrid AI/ML detection capabilities."}
]

class DemoOrchestrator:
    def __init__(self):
        self.is_active = False
        self.current_stage_idx = 0
        self.stage_started_at = 0.0
        self.total_started_at = 0.0
        self.task: Optional[asyncio.Task] = None

    def start(self):
        from backend.simulator.traffic_generator import traffic_simulator
        self.is_active = True
        self.current_stage_idx = 0
        self.stage_started_at = time.time()
        self.total_started_at = time.time()
        traffic_simulator.is_running = True
        traffic_simulator.profile = DEMO_STAGES[0]["profile"]
        traffic_simulator.flows_per_sec = 40

    def stop(self):
        from backend.simulator.traffic_generator import traffic_simulator
        self.is_active = False
        traffic_simulator.is_running = False

    def update_tick(self):
        if not self.is_active:
            return
            
        from backend.simulator.traffic_generator import traffic_simulator
        now = time.time()
        curr_stage = DEMO_STAGES[self.current_stage_idx]
        elapsed_stage = now - self.stage_started_at
        
        if elapsed_stage >= curr_stage["duration_sec"]:
            if self.current_stage_idx < len(DEMO_STAGES) - 1:
                self.current_stage_idx += 1
                self.stage_started_at = now
                next_stage = DEMO_STAGES[self.current_stage_idx]
                traffic_simulator.profile = next_stage["profile"]
                print(f"[Demo Mode] Transitioned to Stage {self.current_stage_idx + 1}: {next_stage['name']}")
            else:
                # Loop back or finish
                self.current_stage_idx = 0
                self.stage_started_at = now
                traffic_simulator.profile = DEMO_STAGES[0]["profile"]

    def get_status(self) -> dict:
        if not self.is_active:
            return {"active": False}
        curr = DEMO_STAGES[self.current_stage_idx]
        now = time.time()
        return {
            "active": True,
            "stage_index": self.current_stage_idx,
            "total_stages": len(DEMO_STAGES),
            "stage_name": curr["name"],
            "profile": curr["profile"],
            "description": curr["description"],
            "stage_elapsed_sec": round(now - self.stage_started_at, 1),
            "stage_total_sec": curr["duration_sec"],
            "total_elapsed_sec": round(now - self.total_started_at, 1)
        }

demo_orchestrator = DemoOrchestrator()
