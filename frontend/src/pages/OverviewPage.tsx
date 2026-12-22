import React from 'react';
import { MetricCards } from '../components/MetricCards';
import { TimelineChart } from '../charts/TimelineChart';
import { ThreatDistributionDonut } from '../charts/ThreatDistributionDonut';
import { NetworkTopologyCanvas } from '../charts/NetworkTopologyCanvas';
import { Alert, SystemMetrics, FlowRecord } from '../types';
import { ShieldAlert, ArrowRight, Eye } from 'lucide-react';

interface OverviewPageProps {
  metrics: SystemMetrics;
  alerts: Alert[];
  recentFlows: FlowRecord[];
  onSelectAlert: (alert: Alert) => void;
  onNavigate: (page: string) => void;
}

export const OverviewPage: React.FC<OverviewPageProps> = ({
  metrics,
  alerts,
  recentFlows,
  onSelectAlert,
  onNavigate,
}) => {
  const threatCounts = {
    'DDoS': alerts.filter(a => a.threat_class === 'DDoS').length,
    'Botnet C2': alerts.filter(a => a.threat_class === 'Botnet C2').length,
    'DGA': alerts.filter(a => a.threat_class === 'DGA').length,
    'DNS Tunnel': alerts.filter(a => a.threat_class === 'DNS Tunnel').length,
    'Encrypted Malware': alerts.filter(a => a.threat_class === 'Encrypted Malware').length,
    'Reconnaissance': alerts.filter(a => a.threat_class === 'Reconnaissance').length,
    'Data Exfiltration': alerts.filter(a => a.threat_class === 'Data Exfiltration').length,
  };

  const distribution = Object.entries(threatCounts).map(([name, value]) => ({ name, value }));

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <MetricCards metrics={metrics} />

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <TimelineChart alerts={alerts} />
        </div>
        <div>
          <ThreatDistributionDonut distribution={distribution} />
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <NetworkTopologyCanvas alerts={alerts} flows={recentFlows} />

        <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl shadow-sm space-y-4 flex flex-col justify-between">
          <div className="flex items-center justify-between">
            <div>
              <h3 className="text-sm font-bold text-white flex items-center gap-2">
                <ShieldAlert className="w-4 h-4 text-rose-400" />
                Live Detected Incidents
              </h3>
              <p className="text-xs text-slate-400">Click any row to open Explainable AI analysis</p>
            </div>
            <button
              onClick={() => onNavigate('alerts')}
              className="text-xs text-cyan-400 hover:text-cyan-300 font-medium flex items-center gap-1"
            >
              View All ({alerts.length}) <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-xs font-mono">
              <thead>
                <tr className="border-b border-slate-800 text-slate-400 text-left">
                  <th className="py-2 px-2">Time</th>
                  <th className="py-2 px-2">Severity</th>
                  <th className="py-2 px-2">Threat</th>
                  <th className="py-2 px-2">Source → Target</th>
                  <th className="py-2 px-2">Conf</th>
                  <th className="py-2 px-2 text-right">Action</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/50">
                {alerts.slice(0, 5).map((a) => {
                  const sevColor =
                    a.severity === 'CRITICAL' ? 'text-rose-400 bg-rose-500/10 border-rose-500/20' :
                    a.severity === 'HIGH' ? 'text-amber-400 bg-amber-500/10 border-amber-500/20' :
                    'text-yellow-400 bg-yellow-500/10 border-yellow-500/20';
                  return (
                    <tr
                      key={a.alert_id}
                      onClick={() => onSelectAlert(a)}
                      className="hover:bg-slate-800/40 cursor-pointer transition-colors"
                    >
                      <td className="py-2.5 px-2 text-slate-400">{a.timestamp.slice(11, 19)}</td>
                      <td className="py-2.5 px-2">
                        <span className={`px-2 py-0.5 rounded text-[10px] font-bold border ${sevColor}`}>
                          {a.severity}
                        </span>
                      </td>
                      <td className="py-2.5 px-2 text-white font-semibold">{a.threat_class}</td>
                      <td className="py-2.5 px-2 text-slate-300 truncate max-w-[150px]">{a.src_ip} → {a.dst_ip}</td>
                      <td className="py-2.5 px-2 text-cyan-300 font-bold">{(a.confidence * 100).toFixed(0)}%</td>
                      <td className="py-2.5 px-2 text-right">
                        <button className="p-1 rounded bg-slate-800 text-slate-400 hover:text-cyan-300">
                          <Eye className="w-3.5 h-3.5" />
                        </button>
                      </td>
                    </tr>
                  );
                })}
                {alerts.length === 0 && (
                  <tr>
                    <td colSpan={6} className="text-center py-8 text-slate-500 font-mono">
                      No active threats detected. Monitoring passive traffic stream...
                    </td>
                  </tr>
                )}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
};
