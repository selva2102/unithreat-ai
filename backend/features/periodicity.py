import numpy as np
from typing import List

def calculate_periodicity_metrics(timestamps: List[float]) -> dict:
    if len(timestamps) < 3:
        return {
            'mean_interval': 0.0,
            'std_interval': 0.0,
            'cv_interval': 1.0,
            'periodicity_score': 0.0,
            'sample_count': len(timestamps)
        }
        
    sorted_ts = sorted(timestamps)
    intervals = [sorted_ts[i] - sorted_ts[i-1] for i in range(1, len(sorted_ts))]
    valid_intervals = [x for x in intervals if x > 0.001]
    
    if len(valid_intervals) < 2:
        return {
            'mean_interval': 0.0,
            'std_interval': 0.0,
            'cv_interval': 1.0,
            'periodicity_score': 0.0,
            'sample_count': len(timestamps)
        }
        
    mean_int = float(np.mean(valid_intervals))
    std_int = float(np.std(valid_intervals))
    cv = std_int / max(mean_int, 0.001)
    
    base_score = 1.0 / (1.0 + (cv * 4.0))
    sample_weight = min(1.0, len(valid_intervals) / 5.0)
    periodicity_score = round(base_score * sample_weight, 3)
    
    return {
        'mean_interval': round(mean_int, 2),
        'std_interval': round(std_int, 2),
        'cv_interval': round(cv, 3),
        'periodicity_score': periodicity_score,
        'sample_count': len(timestamps)
    }
