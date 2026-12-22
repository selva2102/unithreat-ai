import asyncio
import time
import psutil
from collections import deque
from typing import Optional
from backend.features.extractor import feature_engine
from backend.detection.hybrid_detector import hybrid_detector
from backend.streaming.state_manager import state_manager
from backend.streaming.websocket_manager import ws_manager
from backend.database.db import save_flow, save_alert
from backend.models.metric import SystemMetrics

class StreamProcessor:
    def __init__(self, max_queue_size: int = 10000):
        self.queue: asyncio.Queue = asyncio.Queue(maxsize=max_queue_size)
        self.is_running = True
        self.flows_received = 0
        self.flows_processed = 0
        self.flows_dropped = 0
        self.alerts_generated = 0
        self.critical_alerts = 0
        self.latencies = deque(maxlen=500)
        self.recent_alerts_buffer = deque(maxlen=200)
        self.recent_flows_buffer = deque(maxlen=200)
        
        self.threat_counts = {
            "DDoS": 0, "Botnet C2": 0, "DGA": 0, "DNS Tunnel": 0,
            "Reconnaissance": 0, "Data Exfiltration": 0, "Encrypted Malware": 0
        }
        self.last_metric_broadcast = time.time()

    async def enqueue_flow(self, flow: dict):
        self.flows_received += 1
        try:
            self.queue.put_nowait(flow)
        except asyncio.QueueFull:
            self.flows_dropped += 1

    async def run_pipeline(self):
        print("[StreamProcessor] Pipeline worker started.")
        while self.is_running:
            try:
                # Process available flows in batch or single
                flow = await asyncio.wait_for(self.queue.get(), timeout=0.5)
                start_t = time.time()
                
                # 1. Feature Extraction
                features, vector = feature_engine.extract(flow, current_time=start_t)
                
                # 2. Hybrid Detection
                alert = hybrid_detector.evaluate(flow, features, vector, start_time=start_t)
                
                dur_ms = round((time.time() - start_t) * 1000.0, 2)
                self.latencies.append(dur_ms)
                self.flows_processed += 1
                
                self.recent_flows_buffer.append(flow)
                
                # Broadcast flow periodically or if threat
                if alert:
                    self.alerts_generated += 1
                    if alert.severity == "CRITICAL":
                        self.critical_alerts += 1
                    if alert.threat_class in self.threat_counts:
                        self.threat_counts[alert.threat_class] += 1
                        
                    alert_dict = alert.model_dump()
                    self.recent_alerts_buffer.append(alert_dict)
                    
                    # Async save to DB
                    save_alert(alert_dict)
                    
                    # Push alert to WebSocket
                    await ws_manager.broadcast({
                        "type": "alert",
                        "data": alert_dict
                    })
                
                self.queue.task_done()
                
            except asyncio.TimeoutError:
                pass
            except Exception as e:
                print(f"[StreamProcessor] Error processing flow: {e}")

    def get_metrics(self) -> SystemMetrics:
        now = time.time()
        g_stats = state_manager.get_global_stats(window_sec=5.0)
        
        lat_list = list(self.latencies)
        avg_lat = round(sum(lat_list) / max(1, len(lat_list)), 2) if lat_list else 0.0
        p95_lat = round(float(np.percentile(lat_list, 95)), 2) if len(lat_list) >= 10 else avg_lat * 1.5
        p99_lat = round(float(np.percentile(lat_list, 99)), 2) if len(lat_list) >= 10 else avg_lat * 2.0
        
        cpu = psutil.cpu_percent(interval=None)
        mem = psutil.Process().memory_info().rss / (1024 * 1024)
        
        return SystemMetrics(
            flows_received=self.flows_received,
            flows_processed=self.flows_processed,
            flows_dropped=self.flows_dropped,
            alerts_generated=self.alerts_generated,
            current_flows_per_sec=g_stats["flows_per_sec"],
            current_packets_per_sec=g_stats["packets_per_sec"],
            current_bandwidth_mbps=g_stats["bandwidth_mbps"],
            active_sources=g_stats["active_sources"],
            active_destinations=g_stats["active_destinations"],
            threats_detected=self.alerts_generated,
            critical_alerts=self.critical_alerts,
            avg_latency_ms=avg_lat,
            p95_latency_ms=p95_lat,
            p99_latency_ms=p99_lat,
            queue_depth=self.queue.qsize(),
            cpu_percent=cpu,
            memory_mb=round(mem, 1),
            read_only_mode=True,
            payload_decryption="DISABLED",
            production_network_access="NONE"
        )

stream_processor = StreamProcessor()
