import os
import yaml
from typing import Dict, Any
from pathlib import Path

CONFIG_PATH = Path(__file__).resolve().parent.parent / "config.yaml"

def load_config() -> Dict[str, Any]:
    if CONFIG_PATH.exists():
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                return yaml.safe_load(f) or {}
        except Exception:
            pass
    return {
        "server": {"host": "0.0.0.0", "api_port": 8000, "websocket_port": 8000, "cors_origins": ["*"]},
        "database": {"path": "unithreat.db", "alert_retention_max": 5000, "flow_retention_max": 10000},
        "detection": {
            "confidence_threshold": 0.50,
            "weights": {"ml_score": 0.40, "statistical_score": 0.30, "behavioral_score": 0.20, "reputation_or_rarity_score": 0.10},
            "severities": {"low": [0.0, 0.29], "medium": [0.30, 0.59], "high": [0.60, 0.84], "critical": [0.85, 1.00]},
            "rolling_windows": {"instant_sec": 1, "short_sec": 5, "medium_sec": 30, "long_sec": 60, "extended_sec": 300},
            "state_ttl_sec": 600
        },
        "simulator": {"default_flows_per_sec": 50, "max_queue_size": 10000},
        "ml": {
            "model_dir": "ml/models",
            "rf_model_path": "ml/models/rf_classifier.joblib",
            "iforest_model_path": "ml/models/isolation_forest.joblib",
            "scaler_path": "ml/models/scaler.joblib",
            "metadata_path": "ml/models/feature_meta.json",
            "metrics_path": "ml/models/metrics.json"
        }
    }

CONFIG = load_config()
