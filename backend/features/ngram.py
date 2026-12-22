import math
import re
from collections import Counter
from backend.features.entropy import calculate_character_entropy

COMMON_BIGRAMS = {
    'th': 3.56, 'he': 3.07, 'in': 2.43, 'er': 2.05, 'an': 1.99, 're': 1.85, 'on': 1.76, 'at': 1.49,
    'en': 1.45, 'nd': 1.35, 'ti': 1.34, 'es': 1.34, 'or': 1.28, 'te': 1.20, 'of': 1.17, 'ed': 1.17,
    'is': 1.13, 'it': 1.12, 'al': 1.09, 'ar': 1.07, 'st': 1.05, 'to': 1.05, 'nt': 1.04, 'ng': 0.95,
    'se': 0.93, 'ha': 0.93, 'as': 0.87, 'ou': 0.87, 'io': 0.83, 'le': 0.83, 've': 0.83, 'co': 1.80,
    'om': 1.50, 'ne': 1.20, 'et': 1.10, 'ap': 0.90, 'am': 0.90, 'go': 1.10, 'og': 0.90, 'mi': 0.90,
    'ic': 1.20, 'ro': 1.00, 'so': 1.00, 'ft': 0.80, 'ww': 1.50, 'ws': 0.80, 'sv': 0.60
}

def analyze_domain(domain: str) -> dict:
    if not domain or not isinstance(domain, str) or str(domain).lower() in ('nan', 'none', ''):
        return {
            'query_length': 0, 'label_count': 0, 'subdomain_depth': 0,
            'digit_ratio': 0.0, 'unique_character_ratio': 0.0,
            'ngram_score': 0.5, 'character_entropy': 0.0, 'dga_score': 0.0, 'dns_tunnel_score': 0.0
        }
    
    clean_domain = str(domain).lower().strip().rstrip('.')
    labels = clean_domain.split('.')
    main_label = labels[0] if labels else clean_domain
    
    length = len(clean_domain)
    label_count = len(labels)
    subdomain_depth = max(0, label_count - 2)
    
    digits = sum(1 for c in clean_domain if c.isdigit())
    digit_ratio = round(digits / max(1, length), 3)
    
    unique_chars = len(set(clean_domain))
    unique_char_ratio = round(unique_chars / max(1, length), 3)
    
    if len(main_label) >= 2:
        bigram_scores = []
        for i in range(len(main_label) - 1):
            bg = main_label[i:i+2]
            score = COMMON_BIGRAMS.get(bg, 0.01)
            bigram_scores.append(score)
        avg_bigram = sum(bigram_scores) / len(bigram_scores)
        ngram_score = min(1.0, max(0.0, avg_bigram / 2.5))
    else:
        ngram_score = 0.5
        
    char_entropy = calculate_character_entropy(main_label)
    
    dga_indicators = 0.0
    if char_entropy > 3.6:
        dga_indicators += 0.35 * min(1.0, (char_entropy - 3.6) / 1.2)
    if digit_ratio > 0.15:
        dga_indicators += 0.25 * min(1.0, digit_ratio / 0.4)
    if ngram_score < 0.25:
        dga_indicators += 0.25 * (1.0 - (ngram_score / 0.25))
    if len(main_label) > 16:
        dga_indicators += 0.15 * min(1.0, (len(main_label) - 16) / 15)
        
    dga_score = round(min(1.0, max(0.0, dga_indicators)), 3)
    
    tunnel_score = 0.0
    if length > 35:
        tunnel_score += 0.35 * min(1.0, (length - 35) / 30)
    if subdomain_depth >= 2:
        tunnel_score += 0.25 * min(1.0, subdomain_depth / 3)
    if char_entropy > 3.8:
        tunnel_score += 0.20
    if re.search(r'([0-9a-f]{12,}|[0-9a-z]{20,})', main_label):
        tunnel_score += 0.25
        
    dns_tunnel_score = round(min(1.0, max(0.0, tunnel_score)), 3)
    
    return {
        'query_length': length,
        'label_count': label_count,
        'subdomain_depth': subdomain_depth,
        'digit_ratio': digit_ratio,
        'unique_character_ratio': unique_char_ratio,
        'ngram_score': round(ngram_score, 3),
        'character_entropy': char_entropy,
        'dga_score': dga_score,
        'dns_tunnel_score': dns_tunnel_score
    }
