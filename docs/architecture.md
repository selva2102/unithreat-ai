# UniThreat AI — Architecture & Enclave Design

## 1. Unidirectional IP Traffic Principle
UniThreat AI operates strictly inside an observation enclave connected via a physical hardware data diode or passive optical TAP (Test Access Point). In this topology:
- Optical light travels exclusively from the monitored network to the analysis receiver.
- The transmitting fiber line (TX) is physically severed or absent at the hardware layer.
- Strictly zero IP packets, TCP ACKs, RSTs, or mitigation signals can be returned to the monitored industrial SCADA or corporate backbone.

```mermaid
graph LR
    subgraph Monitored Network [Critical Infrastructure / Production Network]
        N1[PLC / SCADA] <--> SW[Core Switch / SPAN Port]
        N2[Enterprise Host] <--> SW
    end

    subgraph Hardware Isolation [Physical Layer]
        SW -.->|Passive Optical TAP| DD[Hardware Data Diode<br/>RX Only / Severed TX]
    end

    subgraph UniThreat AI Enclave [Air-Gapped Analysis Environment]
        DD ==> ING[Stream Ingestion Engine<br/>Async Bounded Queue]
        ING --> FE[Feature Extraction Engine<br/>25-Feature Vector]
        FE --> HYB[Hybrid Detection Layer<br/>Statistical + RF + IF]
        HYB --> DB[(SQLite Database<br/>Bounded Retention)]
        HYB --> WS[WebSocket Live Push]
        WS --> UI[SOC Dark Dashboard]
    end

    classDef danger fill:#fee2e2,stroke:#ef4444,stroke-width:2px;
    classDef safe fill:#ecfdf5,stroke:#10b981,stroke-width:2px;
    classDef enclave fill:#f0fdfa,stroke:#06b6d4,stroke-width:2px;

    class Monitored Network safe;
    class Hardware Isolation danger;
    class UniThreat AI Enclave enclave;
```

## 2. Ingestion & Bounded Memory Pipeline
- **Stream Processor**: An asynchronous producer-consumer queue with a hard maximum depth (`maxsize=10000`). If burst throughput exceeds processing capacity, the oldest unanalyzed packet headers are dropped with counter tracking rather than blocking the stream or growing memory unbounded.
- **Sliding Window State Manager**: Sources, destinations, and beacons are tracked with strict Time-To-Live (TTL) eviction (default 300s). Every 20 seconds, idle records are pruned to guarantee memory stability ($< 250$ MB).

## 3. Storage & Export Layer
- Embedded SQLite database storing flow metadata and alerts with indexed timestamps.
- Retention limits automatically purge records past configurable thresholds (5,000 alerts / 10,000 flows).
- No packet payloads are ever retained or recorded to disk.
