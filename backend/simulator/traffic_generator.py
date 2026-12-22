import random
import time
import uuid
from datetime import datetime, timezone
from ml.training.generate_dataset import (
    generate_benign_flow,
    generate_syn_flood,
    generate_udp_amplification,
    generate_beaconing,
    generate_dga_dns,
    generate_dns_tunnel,
    generate_port_scan,
    generate_exfiltration,
    generate_encrypted_anomaly
)

class TrafficSimulator:
    def __init__(self):
        self.is_running = False
        self.is_paused = False
        self.profile = "Normal"  # Normal, DDoS, Botnet, DGA, DNS Tunnel, Port Scan, Exfiltration, Mixed Attack
        self.flows_per_sec = 50
        self.flow_counter = 0

    def generate_next_flow(self) -> dict:
        self.flow_counter += 1
        now_iso = datetime.now(timezone.utc).isoformat()
        flow_id = f"SIM-{int(time.time()*1000)%10000000:07d}-{self.flow_counter}"
        
        prof = self.profile.lower()
        if prof == "normal":
            flow = generate_benign_flow()
        elif "ddos" in prof:
            flow = generate_syn_flood() if random.random() < 0.7 else generate_udp_amplification()
        elif "botnet" in prof or "beacon" in prof:
            flow = generate_beaconing() if random.random() < 0.6 else generate_benign_flow()
        elif "dga" in prof:
            flow = generate_dga_dns() if random.random() < 0.6 else generate_benign_flow()
        elif "tunnel" in prof or "dns tunnel" in prof:
            flow = generate_dns_tunnel() if random.random() < 0.6 else generate_benign_flow()
        elif "scan" in prof or "recon" in prof:
            flow = generate_port_scan() if random.random() < 0.7 else generate_benign_flow()
        elif "exfil" in prof:
            flow = generate_exfiltration() if random.random() < 0.6 else generate_benign_flow()
        elif "mixed" in prof:
            choice = random.random()
            if choice < 0.35:
                flow = generate_benign_flow()
            elif choice < 0.50:
                flow = generate_syn_flood()
            elif choice < 0.60:
                flow = generate_beaconing()
            elif choice < 0.70:
                flow = generate_dga_dns()
            elif choice < 0.80:
                flow = generate_dns_tunnel()
            elif choice < 0.90:
                flow = generate_port_scan()
            elif choice < 0.95:
                flow = generate_exfiltration()
            else:
                flow = generate_encrypted_anomaly()
        else:
            flow = generate_benign_flow()
            
        flow["flow_id"] = flow_id
        flow["timestamp"] = now_iso
        return flow

traffic_simulator = TrafficSimulator()
