import { useState, useEffect, useRef } from 'react';
import { Alert, SystemMetrics, FlowRecord, DemoStatus } from '../types';
import * as api from '../services/api';

const DEFAULT_METRICS: SystemMetrics = {
  timestamp: new Date().toISOString(),
  flows_received: 0,
  flows_processed: 0,
  flows_dropped: 0,
  alerts_generated: 0,
  current_flows_per_sec: 0,
  current_packets_per_sec: 0,
  current_bandwidth_mbps: 0,
  active_sources: 0,
  active_destinations: 0,
  threats_detected: 0,
  critical_alerts: 0,
  avg_latency_ms: 0,
  p95_latency_ms: 0,
  p99_latency_ms: 0,
  queue_depth: 0,
  cpu_percent: 0,
  memory_mb: 0,
  read_only_mode: true,
  payload_decryption: 'DISABLED',
  production_network_access: 'NONE',
};

export function useUniThreat() {
  const [metrics, setMetrics] = useState<SystemMetrics>(DEFAULT_METRICS);
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [recentFlows, setRecentFlows] = useState<FlowRecord[]>([]);
  const [demoStatus, setDemoStatus] = useState<DemoStatus>({ active: false });
  const [isConnected, setIsConnected] = useState<boolean>(false);
  const [selectedAlert, setSelectedAlert] = useState<Alert | null>(null);
  
  const wsRef = useRef<WebSocket | null>(null);
  const reconnectTimeoutRef = useRef<any>(null);

  // Initial load
  useEffect(() => {
    api.fetchMetrics().then(setMetrics).catch(() => {});
    api.fetchAlerts(50).then(setAlerts).catch(() => {});
  }, []);

  // WebSocket connection loop
  useEffect(() => {
    function connectWs() {
      const proto = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
      const wsUrl = `${proto}//${window.location.host}/ws/live`;
      
      try {
        const ws = new WebSocket(wsUrl);
        wsRef.current = ws;

        ws.onopen = () => {
          setIsConnected(true);
          console.log('[UniThreat WS] Connected');
        };

        ws.onmessage = (event) => {
          try {
            const msg = JSON.parse(event.data);
            if (msg.type === 'telemetry') {
              if (msg.metrics) setMetrics(msg.metrics);
              if (msg.demo_status) setDemoStatus(msg.demo_status);
              if (msg.recent_flows && msg.recent_flows.length > 0) {
                setRecentFlows((prev) => [...msg.recent_flows, ...prev].slice(0, 100));
              }
            } else if (msg.type === 'alert') {
              const newAlert = msg.data as Alert;
              setAlerts((prev) => [newAlert, ...prev].slice(0, 500));
            }
          } catch (e) {
            console.error('[UniThreat WS] Message error:', e);
          }
        };

        ws.onclose = () => {
          setIsConnected(false);
          reconnectTimeoutRef.current = setTimeout(connectWs, 2000);
        };

        ws.onerror = () => {
          ws.close();
        };
      } catch (e) {
        reconnectTimeoutRef.current = setTimeout(connectWs, 2000);
      }
    }

    connectWs();

    return () => {
      if (reconnectTimeoutRef.current) clearTimeout(reconnectTimeoutRef.current);
      if (wsRef.current) wsRef.current.close();
    };
  }, []);

  return {
    metrics,
    alerts,
    recentFlows,
    demoStatus,
    isConnected,
    selectedAlert,
    setSelectedAlert,
    refreshAlerts: () => api.fetchAlerts(100).then(setAlerts),
  };
}
