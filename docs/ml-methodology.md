# UniThreat AI — Machine Learning Methodology & Score Fusion

UniThreat AI employs a defense-in-depth, 4-layer decision architecture:

```mermaid
graph TD
    Flow[Passive Flow Input] --> Ext[25-Feature Extractor]
    Ext --> L1[Layer 1: Statistical & Baseline Engine<br/>Z-Score & Threshold Rules]
    Ext --> L2[Layer 2: Random Forest Ensemble<br/>100 Trees / Balanced Weights]
    Ext --> L3[Layer 3: Isolation Forest<br/>Unsupervised Anomaly Scorer]
    Ext --> L4[Layer 4: Behavioral & Rarity Engine<br/>Periodicity, Fan-Out, Exfil]

    L1 --> Fusion[Hybrid Decision Fusion Layer<br/>Weighted Confidence Calculation]
    L2 --> Fusion
    L3 --> Fusion
    L4 --> Fusion

    Fusion --> Decision{Confidence >= 0.30?}
    Decision -- Yes --> XAI[Explainable AI Engine<br/>Evidence & Attribution]
    XAI --> Alert[Published Incident Alert]
    Decision -- No --> Pass[Stream Nominal Flow]
```

## Score Fusion Formula
The overall threat confidence score $C \in [0, 1]$ is calculated by:
$$C = w_{ml} \cdot P_{ml} + w_{stat} \cdot S_{stat} + w_{beh} \cdot S_{beh} + w_{rar} \cdot S_{rar}$$

Where default weights are:
- $w_{ml} = 0.40$ (Random Forest class probability)
- $w_{stat} = 0.30$ (Statistical baseline deviation score)
- $w_{beh} = 0.20$ (Behavioral score: $\max(\text{periodicity}, \text{fanout}, \text{exfil})$)
- $w_{rar} = 0.10$ (JA3 blacklist or rare destination indicator)

## Severity Scale
- **CRITICAL** ($C \ge 0.85$): Immediate triage required (e.g. active large-scale exfiltration, critical C2 beaconing).
- **HIGH** ($0.60 \le C < 0.85$): Strong anomaly evidence (e.g. high-confidence DGA, aggressive port sweep).
- **MEDIUM** ($0.30 \le C < 0.60$): Moderate deviation from baseline (e.g. sporadic timing anomaly).
- **LOW / BENIGN** ($C < 0.30$): Normal operations.
