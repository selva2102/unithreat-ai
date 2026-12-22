import os
import joblib
import numpy as np
from typing import Tuple, Dict, Any, Optional
from backend.config import CONFIG

CLASSES = ["Benign", "DDoS", "Botnet C2", "DGA", "DNS Tunnel", "Reconnaissance", "Data Exfiltration", "Encrypted Malware"]

class MLClassifier:
    def __init__(self):
        self.model = None
        self.is_loaded = False
        self.load_model()

    def load_model(self):
        model_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), CONFIG.get("ml", {}).get("rf_model_path", "ml/models/rf_classifier.joblib"))
        if os.path.exists(model_path):
            try:
                self.model = joblib.load(model_path)
                self.is_loaded = True
                print(f"[MLClassifier] Loaded Random Forest model from {model_path}")
            except Exception as e:
                print(f"[MLClassifier] Warning: Could not load model ({e}), falling back to statistical rules.")
                self.is_loaded = False
        else:
            self.is_loaded = False

    def predict(self, feature_vector: np.ndarray) -> Tuple[str, float, Dict[str, float]]:
        if not self.is_loaded or self.model is None:
            return "Benign", 0.0, {}
        
        try:
            X = feature_vector.reshape(1, -1)
            probs = self.model.predict_proba(X)[0]
            classes = self.model.classes_
            
            prob_dict = {str(c): float(p) for c, p in zip(classes, probs)}
            best_idx = np.argmax(probs)
            pred_class = str(classes[best_idx])
            pred_prob = float(probs[best_idx])
            return pred_class, pred_prob, prob_dict
        except Exception as e:
            return "Benign", 0.0, {}

ml_classifier = MLClassifier()
