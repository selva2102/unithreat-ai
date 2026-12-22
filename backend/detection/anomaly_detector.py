import os
import joblib
import numpy as np
from typing import Tuple
from backend.config import CONFIG

class AnomalyDetector:
    def __init__(self):
        self.model = None
        self.is_loaded = False
        self.load_model()

    def load_model(self):
        model_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), CONFIG.get("ml", {}).get("iforest_model_path", "ml/models/isolation_forest.joblib"))
        if os.path.exists(model_path):
            try:
                self.model = joblib.load(model_path)
                self.is_loaded = True
                print(f"[AnomalyDetector] Loaded Isolation Forest model from {model_path}")
            except Exception as e:
                print(f"[AnomalyDetector] Warning: Could not load Isolation Forest ({e})")
                self.is_loaded = False
        else:
            self.is_loaded = False

    def score(self, feature_vector: np.ndarray) -> float:
        if not self.is_loaded or self.model is None:
            return 0.10
        try:
            X = feature_vector.reshape(1, -1)
            raw_score = self.model.decision_function(X)[0]
            norm_score = 1.0 / (1.0 + np.exp(raw_score * 5.0))
            return float(round(norm_score, 3))
        except Exception:
            return 0.10

anomaly_detector = AnomalyDetector()
