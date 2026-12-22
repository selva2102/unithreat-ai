import pytest
from backend.features.entropy import calculate_shannon_entropy, calculate_character_entropy
from backend.features.ngram import analyze_domain
from backend.features.periodicity import calculate_periodicity_metrics
from backend.features.fanout import calculate_scan_metrics
from backend.features.exfil import calculate_exfiltration_metrics

def test_entropy():
    data = ["A", "B", "C", "D", "E", "F", "G", "H"]
    ent = calculate_shannon_entropy(data)
    assert 0.95 <= ent <= 1.0

    skewed = ["Target"] * 100 + ["Other1", "Other2"]
    ent_skewed = calculate_shannon_entropy(skewed)
    assert ent_skewed < 0.30

    ent_normal = calculate_character_entropy("google.com")
    ent_dga = calculate_character_entropy("xj3k92jd8s8a7sd9bzx.org")
    assert ent_dga > ent_normal

def test_domain_analysis_dga_and_tunnel():
    benign = analyze_domain("google.com")
    assert benign["dga_score"] < 0.20
    assert benign["dns_tunnel_score"] < 0.20

    dga = analyze_domain("qx98mzxk19al294nvk28.top")
    assert dga["dga_score"] > 0.50
    assert dga["character_entropy"] > 3.5

    tunnel = analyze_domain("7a9f82c418e90a1b82f09348c21a99f8.tunnel.evil.com")
    assert tunnel["dns_tunnel_score"] > 0.40
    assert tunnel["query_length"] > 40

def test_periodicity():
    timestamps = [100.0, 130.1, 160.0, 190.1, 220.0, 250.1]
    res = calculate_periodicity_metrics(timestamps)
    assert 29.5 <= res["mean_interval"] <= 30.5
    assert res["cv_interval"] < 0.05
    assert res["periodicity_score"] >= 0.70

    rand_ts = [100.0, 102.5, 140.0, 142.1, 290.0]
    res_r = calculate_periodicity_metrics(rand_ts)
    assert res_r["periodicity_score"] < 0.60

def test_fanout_and_scan():
    res_h = calculate_scan_metrics(unique_dst_ips=30, unique_dst_ports=1, total_flows=30, window_sec=2.0)
    assert res_h["horizontal_scan_score"] > 0.60
    assert res_h["fanout_rate"] == 15.0

    res_v = calculate_scan_metrics(unique_dst_ips=1, unique_dst_ports=25, total_flows=25, window_sec=1.0)
    assert res_v["vertical_scan_score"] > 0.60

def test_exfiltration():
    res = calculate_exfiltration_metrics(
        outbound_bytes=8000000,
        inbound_bytes=40000,
        duration_ms=45000,
        is_rare_dest=True
    )
    assert res["outbound_inbound_ratio"] > 100.0
    assert res["exfiltration_score"] > 0.60
