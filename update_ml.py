import os

def w(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"Wrote: {path}")

train_code = """import os
import sys
import json
import time
import joblib
import numpy as np
import pandas as pd
from datetime import datetime, timezone
from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

# Ensure project root is on sys.path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend.features.extractor import FEATURE_NAMES, feature_engine
from backend.streaming.state_manager import StateManager

def train_models():
    print("[ML Pipeline] Generating training dataset...")
    from ml.training.generate_dataset import build_full_dataset
    df = build_full_dataset(4000)
    
    sm = StateManager()
    X_list = []
    y_list = []
    
    print(f"[ML Pipeline] Extracting features for {len(df)} flows...")
    for idx, row in df.iterrows():
        flow_dict = row.to_dict()
        feat_dict, vector = feature_engine.extract(flow_dict, current_time=time.time())
        X_list.append(vector)
        y_list.append(row["label"])
        
    X = np.array(X_list, dtype=np.float32)
    y = np.array(y_list)
    X = np.nan_to_num(X, nan=0.0, posinf=1.0, neginf=0.0)
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    print("[ML Pipeline] Training Random Forest Classifier...")
    rf = RandomForestClassifier(
        n_estimators=100,
        max_depth=16,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    )
    rf.fit(X_train, y_train)
    
    y_pred = rf.predict(X_test)
    acc = float(accuracy_score(y_test, y_pred))
    prec = float(precision_score(y_test, y_pred, average="weighted", zero_division=0))
    rec = float(recall_score(y_test, y_pred, average="weighted", zero_division=0))
    f1 = float(f1_score(y_test, y_pred, average="weighted", zero_division=0))
    
    print(f"Random Forest Validation Accuracy: {acc*100:.2f}% | F1: {f1*100:.2f}%")
    
    print("[ML Pipeline] Training Isolation Forest for anomaly detection...")
    X_benign = X_train[y_train == "Benign"]
    iforest = IsolationForest(
        n_estimators=100,
        contamination=0.05,
        random_state=42,
        n_jobs=-1
    )
    iforest.fit(X_benign)
    
    importances = rf.feature_importances_
    feat_imp = [
        {"feature": name, "importance": float(round(imp, 4))}
        for name, imp in sorted(zip(FEATURE_NAMES, importances), key=lambda x: x[1], reverse=True)
    ]
    
    os.makedirs(os.path.join(PROJECT_ROOT, "ml", "models"), exist_ok=True)
    joblib.dump(rf, os.path.join(PROJECT_ROOT, "ml", "models", "rf_classifier.joblib"))
    joblib.dump(iforest, os.path.join(PROJECT_ROOT, "ml", "models", "isolation_forest.joblib"))
    joblib.dump(scaler, os.path.join(PROJECT_ROOT, "ml", "models", "scaler.joblib"))
    
    metrics = {
        "model_type": "Random Forest Classifier (Ensemble)",
        "anomaly_model": "Isolation Forest (Unsupervised)",
        "dataset_type": "DEMO DATASET METRICS",
        "training_samples": len(X_train),
        "test_samples": len(X_test),
        "accuracy": round(acc * 100, 2),
        "precision": round(prec * 100, 2),
        "recall": round(rec * 100, 2),
        "f1_score": round(f1 * 100, 2),
        "features_count": len(FEATURE_NAMES),
        "feature_names": FEATURE_NAMES,
        "feature_importance": feat_imp,
        "classes": list(rf.classes_),
        "trained_at": datetime.now(timezone.utc).isoformat()
    }
    
    with open(os.path.join(PROJECT_ROOT, "ml", "models", "metrics.json"), "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
        
    with open(os.path.join(PROJECT_ROOT, "ml", "models", "feature_meta.json"), "w", encoding="utf-8") as f:
        json.dump({"features": FEATURE_NAMES, "top_features": feat_imp[:10]}, f, indent=2)
        
    print("[ML Pipeline] Successfully saved models and metadata to ml/models/")
    return metrics

if __name__ == "__main__":
    train_models()
"""
w("ml/training/train.py", train_code)

eval_code = """import os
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
"""
w("ml/training/evaluate.py", eval_code)
