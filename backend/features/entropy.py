import math
from collections import Counter
from typing import Sequence, Any

def calculate_shannon_entropy(data: Sequence[Any]) -> float:
    if not data or len(data) <= 1:
        return 0.0
    counts = Counter(data)
    total = len(data)
    entropy = 0.0
    for count in counts.values():
        p = count / total
        if p > 0:
            entropy -= p * math.log2(p)
    max_entropy = math.log2(min(total, len(counts))) if len(counts) > 1 else 1.0
    if max_entropy <= 0:
        return 0.0
    normalized = entropy / max_entropy
    return max(0.0, min(1.0, normalized))

def calculate_character_entropy(text: str) -> float:
    if not text:
        return 0.0
    counts = Counter(text.lower())
    total = len(text)
    entropy = 0.0
    for count in counts.values():
        p = count / total
        if p > 0:
            entropy -= p * math.log2(p)
    return round(entropy, 3)

calculate_distribution_entropy = calculate_shannon_entropy
