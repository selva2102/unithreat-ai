import os
import sys
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend.features.extractor import FEATURE_NAMES, feature_engine
from backend.streaming.state_manager import StateManager

def evaluate_models():
    model_path = os.path.join(PROJECT_ROOT, "ml", "models", "rf_classifier.joblib")
    if not os.path.exists(model_path):
        print("Model file not found. Running training first...")
        from ml.training.train import train_models
        train_models()
        
    rf = joblib.load(model_path)
    
    print("[Evaluation] Loading evaluation dataset...")
    csv_p = os.path.join(PROJECT_ROOT, "datasets", "sample_flows", "demo_flows.csv")
    df = pd.read_csv(csv_p)
    
    sm = StateManager()
    X_list, y_list = [], []
    for _, row in df.iterrows():
        f_dict = row.to_dict()
        _, vec = feature_engine.extract(f_dict)
        X_list.append(vec)
        y_list.append(row["label"])
        
    X = np.nan_to_num(np.array(X_list, dtype=np.float32), nan=0.0)
    y_true = np.array(y_list)
    y_pred = rf.predict(X)
    
    report = classification_report(y_true, y_pred, output_dict=True, zero_division=0)
    labels = list(rf.classes_)
    cm = confusion_matrix(y_true, y_pred, labels=labels)
    
    eval_result = {
        "dataset_label": "DEMO DATASET METRICS",
        "total_evaluated": len(X),
        "overall_accuracy": round(report["accuracy"] * 100, 2),
        "macro_avg_f1": round(report["macro avg"]["f1-score"] * 100, 2),
        "weighted_avg_f1": round(report["weighted avg"]["f1-score"] * 100, 2),
        "classes": labels,
        "confusion_matrix": cm.tolist(),
        "per_class_report": {
            k: {
                "precision": round(v["precision"] * 100, 2),
                "recall": round(v["recall"] * 100, 2),
                "f1_score": round(v["f1-score"] * 100, 2),
                "support": v["support"]
            }
            for k, v in report.items() if k not in ("accuracy", "macro avg", "weighted avg")
        }
    }
    
    os.makedirs(os.path.join(PROJECT_ROOT, "ml", "evaluation"), exist_ok=True)
    with open(os.path.join(PROJECT_ROOT, "ml", "evaluation", "eval_report.json"), "w", encoding="utf-8") as f:
        json.dump(eval_result, f, indent=2)
        
    print("[Evaluation] Evaluation complete. Report written to ml/evaluation/eval_report.json")
    print(f"Overall Accuracy: {eval_result['overall_accuracy']}%")
    return eval_result

if __name__ == "__main__":
    evaluate_models()
