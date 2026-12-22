import React from 'react';
import { Activity, ShieldAlert, Wifi, Users, Layers, AlertTriangle } from 'lucide-react';
import { SystemMetrics } from '../types';

interface MetricCardsProps {
  metrics: SystemMetrics;
}

export const MetricCards: React.FC<MetricCardsProps> = ({ metrics }) => {
  const cards = [
    {
      title: 'Flows / Sec',
      value: metrics.current_flows_per_sec.toLocaleString(),
      subtext: `${metrics.flows_processed.toLocaleString()} total processed`,
      icon: Activity,
      color: 'text-cyan-400',
      bgColor: 'bg-cyan-500/10',
      borderColor: 'border-cyan-500/20',
    },
    {
      title: 'Packets / Sec',
      value: metrics.current_packets_per_sec >= 1000 ? `${(metrics.current_packets_per_sec / 1000).toFixed(1)}K` : metrics.current_packets_per_sec.toFixed(0),
      subtext: `Queue Depth: ${metrics.queue_depth}`,
      icon: Layers,
      color: 'text-indigo-400',
      bgColor: 'bg-indigo-500/10',
      borderColor: 'border-indigo-500/20',
    },
    {
      title: 'Observed Bandwidth',
      value: `${metrics.current_bandwidth_mbps.toFixed(1)} Mbps`,
      subtext: 'Passively captured',
      icon: Wifi,
      color: 'text-blue-400',
      bgColor: 'bg-blue-500/10',
      borderColor: 'border-blue-500/20',
    },
    {
      title: 'Active Endpoints',
      value: `${metrics.active_sources} / ${metrics.active_destinations}`,
      subtext: 'Sources / Destinations',
      icon: Users,
      color: 'text-emerald-400',
      bgColor: 'bg-emerald-500/10',
      borderColor: 'border-emerald-500/20',
    },
    {
      title: 'Threats Detected',
      value: metrics.threats_detected.toLocaleString(),
      subtext: `Latency: ${metrics.avg_latency_ms} ms (P95: ${metrics.p95_latency_ms}ms)`,
      icon: ShieldAlert,
      color: 'text-amber-400',
      bgColor: 'bg-amber-500/10',
      borderColor: 'border-amber-500/20',
    },
    {
      title: 'Critical Alerts',
      value: metrics.critical_alerts.toLocaleString(),
      subtext: metrics.critical_alerts > 0 ? 'Actionable triage required' : 'System nominal',
      icon: AlertTriangle,
      color: metrics.critical_alerts > 0 ? 'text-rose-400' : 'text-slate-400',
      bgColor: metrics.critical_alerts > 0 ? 'bg-rose-500/10' : 'bg-slate-800/40',
      borderColor: metrics.critical_alerts > 0 ? 'border-rose-500/30' : 'border-slate-800',
    },
  ];

  return (
    <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-3">
      {cards.map((card, idx) => {
        const Icon = card.icon;
        return (
          <div
            key={idx}
            className={`p-3.5 rounded-xl bg-[#0f172a] border ${card.borderColor} flex flex-col justify-between shadow-sm`}
          >
            <div className="flex items-center justify-between mb-2">
              <span className="text-xs font-medium text-slate-400">{card.title}</span>
              <div className={`p-1.5 rounded-lg ${card.bgColor}`}>
                <Icon className={`w-4 h-4 ${card.color}`} />
              </div>
            </div>
            <div>
              <div className="text-xl font-bold font-mono text-white tracking-tight">{card.value}</div>
              <div className="text-[11px] text-slate-400 mt-1 truncate">{card.subtext}</div>
            </div>
          </div>
        );
      })}
    </div>
  );
};
