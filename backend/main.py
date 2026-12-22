import asyncio
import time
from contextlib import asynccontextmanager
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from backend.config import CONFIG
from backend.database.db import init_db
from backend.api.routes import router
from backend.streaming.websocket_manager import ws_manager
from backend.ingestion.stream_processor import stream_processor
from backend.simulator.traffic_generator import traffic_simulator
from backend.simulator.demo_orchestrator import demo_orchestrator

background_tasks = []

async def simulator_worker():
    print("[SimulatorWorker] Starting synthetic flow generator loop...")
    while True:
        try:
            demo_orchestrator.update_tick()
            
            if traffic_simulator.is_running and not traffic_simulator.is_paused:
                fps = max(1, min(1000, traffic_simulator.flows_per_sec))
                batch_size = max(1, fps // 10)
                interval = 0.1
                
                for _ in range(batch_size):
                    flow = traffic_simulator.generate_next_flow()
                    await stream_processor.enqueue_flow(flow)
                    
                await asyncio.sleep(interval)
            else:
                await asyncio.sleep(0.2)
        except asyncio.CancelledError:
            break
        except Exception as e:
            print(f"[SimulatorWorker] Error: {e}")
            await asyncio.sleep(0.5)

async def telemetry_broadcast_worker():
    print("[TelemetryWorker] Starting WebSocket metrics push loop...")
    while True:
        try:
            await asyncio.sleep(1.0)
            if ws_manager.active_connections:
                metrics = stream_processor.get_metrics().model_dump()
                demo_st = demo_orchestrator.get_status()
                
                recent_alerts = list(stream_processor.recent_alerts_buffer)[-5:] if stream_processor.recent_alerts_buffer else []
                recent_flows = list(stream_processor.recent_flows_buffer)[-5:] if stream_processor.recent_flows_buffer else []
                
                await ws_manager.broadcast({
                    "type": "telemetry",
                    "metrics": metrics,
                    "demo_status": demo_st,
                    "recent_alerts": recent_alerts,
                    "recent_flows": recent_flows
                })
        except asyncio.CancelledError:
            break
        except Exception as e:
            print(f"[TelemetryWorker] Broadcast error: {e}")
            await asyncio.sleep(1.0)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("[UniThreat AI] Initializing SQLite database...")
    init_db()
    
    print("[UniThreat AI] Starting background workers...")
    task1 = asyncio.create_task(stream_processor.run_pipeline())
    task2 = asyncio.create_task(simulator_worker())
    task3 = asyncio.create_task(telemetry_broadcast_worker())
    background_tasks.extend([task1, task2, task3])
    
    # Auto-seed initial benign traffic
    traffic_simulator.is_running = True
    traffic_simulator.profile = "Normal"
    traffic_simulator.flows_per_sec = 25
    
    yield
    
    # Shutdown
    print("[UniThreat AI] Shutting down background tasks...")
    for t in background_tasks:
        t.cancel()

app = FastAPI(
    title="UniThreat AI Backend",
    description="AI-Based Cyber Threat Detection in Unidirectional Passive IP Traffic",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")

@app.websocket("/ws/live")
async def websocket_live_endpoint(websocket: WebSocket):
    await ws_manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            # Client heartbeats or commands
            if data == "ping":
                await websocket.send_text("pong")
    except WebSocketDisconnect:
        await ws_manager.disconnect(websocket)
    except Exception:
        await ws_manager.disconnect(websocket)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)
