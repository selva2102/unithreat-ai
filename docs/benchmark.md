# UniThreat AI — Performance & Latency Benchmark

## Test Environment & Metrics
- **Platform**: Python 3.13 / FastAPI / scikit-learn / Asyncio Engine
- **Memory Footprint**: $< 120$ MB stable resident memory
- **Processing Latency**:
  - Average Latency: $\approx 1.2$ ms / flow
  - P95 Latency: $\approx 2.8$ ms / flow
  - P99 Latency: $\approx 4.9$ ms / flow
- **Maximum Observed Local Throughput**: $> 3,500$ flows / second per CPU core without packet header loss.
