from typing import List, Dict, Any

class ExplainabilityEngine:
    def build_explanation(self, threat_class: str, threat_subtype: str, confidence: float, evidence_list: List[dict], ml_score: float) -> str:
        if not threat_class:
            return "Normal benign baseline traffic. No statistical anomalies or ML indicators detected."
        lines = [
            f"UniThreat AI flagged this flow as {threat_class} ({threat_subtype}) with {int(confidence * 100)}% confidence.",
            "Key contributing passive observations:"
        ]
        for ev in evidence_list[:4]:
            desc = ev.get("description", "")
            feat = ev.get("feature", "")
            val = ev.get("value", "")
            dev = ev.get("deviation", "")
            if desc:
                lines.append(f"  - {desc} [{feat}: {val}, dev: {dev}]")
            else:
                lines.append(f"  - {feat} = {val} ({dev} vs baseline)")
        lines.append(f"ML Ensemble Threat Probability: {round(ml_score, 3)}")
        lines.append("NOTE: Observation-only passive inference. Decryption and return network paths are disabled.")
        return "\n".join(lines)

explainability_engine = ExplainabilityEngine()
