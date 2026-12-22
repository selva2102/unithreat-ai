# UniThreat AI

> **AI-Based Detection of Cyber Threats in Unidirectional IP Traffic**  
> *Defensive Cybersecurity Platform for Critical Infrastructure, Data Diodes, and Passive Optical TAPs.*

---

## Key Highlights
- **100% Strict Read-Only Architecture**: Zero return path, zero inline blocking, zero active probing.
- **6 Core Defensive Threat Classifiers**: Volumetric DDoS, Botnet C2 Beaconing, DGA & DNS Tunnelling, Encrypted Malware Fingerprinting, Reconnaissance Scans, and Data Exfiltration.
- **4-Layer Hybrid Detection Engine**: Statistical Baselines + Supervised Random Forest (99.9% accuracy) + Unsupervised Isolation Forest Anomaly Detection + Behavioral Heuristics.
- **SOC Dark Dashboard**: 14 views built with React 19, TypeScript, Vite, Tailwind CSS, and Recharts.
- **Automated 8-Stage Demo Sequence**: Visible stage progression demonstrating all attack vectors in real-time.
- **Local Replay & Benchmark Engines**: Stream historical PCAP/CSV flows and measure throughput/latency.

---

## Quickstart

### Prerequisites
- Python 3.10+
- Node.js 18+

### 1. Install & Setup Backend
```bash
pip install -r requirements.txt
python ml/training/generate_dataset.py
python ml/training/train.py
```

### 2. Install & Build Frontend
```bash
cd frontend
npm install
npm run build
cd ..
```

### 3. Launch the Application
```bash
# Windows
start.bat

# Linux / macOS
./start.sh
```
Open **http://localhost:5173** to access the SOC Dashboard.

---

## Automated Test Suite
Run the test suite with:
```bash
pytest -v
```

---

## Architecture Diagram

```mermaid
graph LR
    subgraph Monitored Network [Monitored Network]
        TAP[Passive Optical TAP / SPAN]
    end

    subgraph Hardware Isolation [Physical Isolation]
        TAP ==>|One-Way Fiber| DD[Hardware Data Diode<br/>Severed TX]
    end

    subgraph UniThreat AI Enclave [UniThreat AI Analysis Enclave]
        DD ==> Q[Bounded Memory Stream Processor]
        Q --> FE[25-Feature Vector Engine]
        FE --> HYB[Hybrid Detection Fusion<br/>Statistical + RF + IF]
        HYB --> DB[(SQLite Database)]
        HYB --> WS[WebSocket Live Push]
        WS --> UI[SOC Dark Dashboard]
    end
```

---

## License
Apache-2.0. Built for defensive critical infrastructure monitoring.
