import asyncio
import os
import time
import pandas as pd
from typing import Optional

class ReplayEngine:
    def __init__(self):
        self.is_replaying = False
        self.is_paused = False
        self.flows_replayed = 0
        self.alerts_triggered = 0
        self.speed = 1.0
        self.task: Optional[asyncio.Task] = None
        self.dataset_path = "datasets/sample_flows/demo_flows.csv"

    async def start_replay(self, dataset_path: Optional[str] = None, speed: float = 1.0, flows_per_sec: int = 100):
        from backend.ingestion.stream_processor import stream_processor
        self.dataset_path = dataset_path or self.dataset_path
        self.speed = speed
        self.flows_replayed = 0
        self.is_replaying = True
        self.is_paused = False
        
        if not os.path.exists(self.dataset_path):
            print(f"[Replay] File not found: {self.dataset_path}")
            return
            
        print(f"[Replay] Starting incremental replay from {self.dataset_path} at {flows_per_sec} flows/sec")
        
        df = pd.read_csv(self.dataset_path)
        delay = 1.0 / max(1, flows_per_sec * speed)
        
        for idx, row in df.iterrows():
            if not self.is_replaying:
                break
            while self.is_paused:
                await asyncio.sleep(0.2)
                
            flow_dict = row.to_dict()
            flow_dict["flow_id"] = f"RPL-{idx+1:06d}"
            flow_dict["timestamp"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            
            await stream_processor.enqueue_flow(flow_dict)
            self.flows_replayed += 1
            
            await asyncio.sleep(delay)
            
        self.is_replaying = False
        print(f"[Replay] Finished replaying {self.flows_replayed} flows.")

    def stop_replay(self):
        self.is_replaying = False
        self.is_paused = False

replay_engine = ReplayEngine()
