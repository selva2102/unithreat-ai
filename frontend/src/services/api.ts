import { Alert, SystemMetrics, ModelMetadata } from '../types';

const API_BASE = '/api';

export async function fetchHealth() {
  const res = await fetch(`${API_BASE}/health`);
  return res.json();
}

export async function fetchMetrics(): Promise<SystemMetrics> {
  const res = await fetch(`${API_BASE}/metrics`);
  return res.json();
}

export async function fetchAlerts(limit: number = 100, threatClass?: string): Promise<Alert[]> {
  const url = new URL(`${window.location.origin}${API_BASE}/alerts`);
  url.searchParams.set('limit', String(limit));
  if (threatClass) url.searchParams.set('threat_class', threatClass);
  const res = await fetch(url.toString());
  return res.json();
}

export async function fetchAlertById(alertId: string): Promise<Alert> {
  const res = await fetch(`${API_BASE}/alerts/${alertId}`);
  return res.json();
}

export async function fetchTrafficAnalytics() {
  const res = await fetch(`${API_BASE}/traffic`);
  return res.json();
}

export async function fetchThreatAnalytics() {
  const res = await fetch(`${API_BASE}/threats`);
  return res.json();
}

export async function fetchModelsInfo(): Promise<ModelMetadata> {
  const res = await fetch(`${API_BASE}/models`);
  return res.json();
}

export async function fetchDatasetInfo() {
  const res = await fetch(`${API_BASE}/dataset`);
  return res.json();
}

export async function startSimulator(profile: string = 'Normal', flowsPerSec: number = 50) {
  const res = await fetch(`${API_BASE}/simulator/start`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ profile, flows_per_sec: flowsPerSec }),
  });
  return res.json();
}

export async function stopSimulator() {
  const res = await fetch(`${API_BASE}/simulator/stop`, { method: 'POST' });
  return res.json();
}

export async function pauseSimulator() {
  const res = await fetch(`${API_BASE}/simulator/pause`, { method: 'POST' });
  return res.json();
}

export async function startDemo() {
  const res = await fetch(`${API_BASE}/demo/start`, { method: 'POST' });
  return res.json();
}

export async function stopDemo() {
  const res = await fetch(`${API_BASE}/demo/stop`, { method: 'POST' });
  return res.json();
}

export async function startReplay(datasetPath?: string, speed: number = 1.0, flowsPerSec: number = 100) {
  const res = await fetch(`${API_BASE}/replay/start`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ dataset_path: datasetPath, speed, flows_per_sec: flowsPerSec }),
  });
  return res.json();
}

export async function stopReplay() {
  const res = await fetch(`${API_BASE}/replay/stop`, { method: 'POST' });
  return res.json();
}

export async function trainModels() {
  const res = await fetch(`${API_BASE}/models/train`, { method: 'POST' });
  return res.json();
}

export async function runBenchmark(targetFlowsPerSec: number = 1000, durationSec: number = 3.0) {
  const res = await fetch(`${API_BASE}/benchmark/run`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ target_flows_per_sec: targetFlowsPerSec, duration_sec: durationSec }),
  });
  return res.json();
}

export async function clearAllData() {
  const res = await fetch(`${API_BASE}/clear`, { method: 'POST' });
  return res.json();
}
