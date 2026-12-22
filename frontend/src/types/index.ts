export interface FlowRecord {
  id?: number;
  timestamp: string;
  flow_id?: string;
  src_ip: string;
  dst_ip: string;
  src_port: number;
  dst_port: number;
  protocol: string;
  packets: number;
  bytes: number;
  duration_ms: number;
  tcp_flags?: string | null;
  tls_version?: string | null;
  ja3?: string | null;
  ja4?: string | null;
  sni?: string | null;
  dns_query?: string | null;
  dns_qtype?: string | null;
  dns_rcode?: string | null;
  direction?: string;
  label?: string | null;
}

export interface SupportingEvidence {
  feature: string;
  value: any;
  baseline?: any;
  deviation?: string;
  description?: string;
}

export interface Alert {
  alert_id: string;
  timestamp: string;
  flow_id?: string;
  src_ip: string;
  dst_ip: string;
  src_port?: number;
  dst_port?: number;
  protocol?: string;
  threat_class: string;
  threat_subtype: string;
  severity: "LOW" | "MEDIUM" | "HIGH" | "CRITICAL";
  confidence: number;
  supporting_evidence: SupportingEvidence[];
  model: string;
  detection_latency_ms: number;
  read_only: boolean;
  explanation?: string;
}

export interface SystemMetrics {
  timestamp: string;
  flows_received: number;
  flows_processed: number;
  flows_dropped: number;
  alerts_generated: number;
  current_flows_per_sec: number;
  current_packets_per_sec: number;
  current_bandwidth_mbps: number;
  active_sources: number;
  active_destinations: number;
  threats_detected: number;
  critical_alerts: number;
  avg_latency_ms: number;
  p95_latency_ms: number;
  p99_latency_ms: number;
  queue_depth: number;
  cpu_percent: number;
  memory_mb: number;
  read_only_mode: boolean;
  payload_decryption: string;
  production_network_access: string;
}

export interface DemoStatus {
  active: boolean;
  stage_index?: number;
  total_stages?: number;
  stage_name?: string;
  profile?: string;
  description?: string;
  stage_elapsed_sec?: number;
  stage_total_sec?: number;
  total_elapsed_sec?: number;
}

export interface FeatureImportance {
  feature: string;
  importance: number;
}

export interface ModelMetadata {
  model_type: string;
  anomaly_model: string;
  dataset_type: string;
  training_samples: number;
  test_samples: number;
  accuracy: number;
  precision: number;
  recall: number;
  f1_score: number;
  features_count: number;
  feature_names: string[];
  feature_importance: FeatureImportance[];
  classes: string[];
  trained_at?: string;
}
