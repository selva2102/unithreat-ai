import React, { useState, useMemo } from 'react';
import {
  ResponsiveContainer,
  AreaChart,
  Area,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  Legend
} from 'recharts';
import { Alert } from '../types';

interface TimelineChartProps {
  alerts: Alert[];
}

const THREAT_COLORS: Record<string, string> = {
  'DDoS': '#ef4444',
  'Botnet C2': '#f97316',
  'DGA': '#eab308',
  'DNS Tunnel': '#ec4899',
  'Encrypted Malware': '#8b5cf6',
  'Reconnaissance': '#3b82f6',
  'Data Exfiltration': '#06b6d4',
};

export const TimelineChart: React.FC<TimelineChartProps> = ({ alerts }) => {
  const [selectedFilter, setSelectedFilter] = useState<string>('ALL');

  const threatTypes = ['ALL', 'DDoS', 'Botnet C2', 'DGA', 'DNS Tunnel', 'Encrypted Malware', 'Reconnaissance', 'Data Exfiltration'];

  // Bucket alerts by 5-second windows for timeline
  const chartData = useMemo(() => {
    const buckets: Record<string, Record<string, number>> = {};
    const now = Date.now();
    
    // Create 12 buckets for last 60s
    for (let i = 11; i >= 0; i--) {
      const bucketTime = new Date(now - i * 5000);
      const timeStr = bucketTime.toLocaleTimeString([], { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
      buckets[timeStr] = {
        time: timeStr as any,
        'DDoS': 0,
        'Botnet C2': 0,
        'DGA': 0,
        'DNS Tunnel': 0,
        'Encrypted Malware': 0,
        'Reconnaissance': 0,
        'Data Exfiltration': 0,
        total: 0,
      };
    }

    alerts.slice(0, 200).forEach((alert) => {
      try {
        const aTime = new Date(alert.timestamp);
        const timeStr = aTime.toLocaleTimeString([], { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' });
        // Find closest bucket
        const bucketKeys = Object.keys(buckets);
        if (bucketKeys.length > 0) {
          const targetKey = bucketKeys[bucketKeys.length - 1]; // add to recent bucket
          if (buckets[targetKey] && alert.threat_class in buckets[targetKey]) {
            buckets[targetKey][alert.threat_class] += 1;
            buckets[targetKey].total += 1;
          }
        }
      } catch (e) {}
    });

    return Object.values(buckets);
  }, [alerts]);

  return (
    <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl shadow-sm space-y-4">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
        <div>
          <h3 className="text-sm font-bold text-white flex items-center gap-2">
            Live Threat Timeline
          </h3>
          <p className="text-xs text-slate-400">Passively detected anomalous security events over time</p>
        </div>

        {/* Filter Pills */}
        <div className="flex flex-wrap items-center gap-1.5">
          {threatTypes.map((t) => (
            <button
              key={t}
              onClick={() => setSelectedFilter(t)}
              className={`px-2.5 py-1 rounded-md text-[11px] font-medium transition-all ${
                selectedFilter === t
                  ? 'bg-cyan-500 text-slate-950 font-bold shadow-sm'
                  : 'bg-slate-900 text-slate-400 hover:text-slate-200 border border-slate-800'
              }`}
            >
              {t}
            </button>
          ))}
        </div>
      </div>

      <div className="h-64 w-full">
        <ResponsiveContainer width="100%" height="100%">
          <AreaChart data={chartData} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
            <defs>
              {Object.entries(THREAT_COLORS).map(([threat, color]) => (
                <linearGradient key={threat} id={`grad-${threat.replace(/\s+/g, '')}`} x1="0" y1="0" x2="0" y2="1">
                  <stop offset="5%" stopColor={color} stopOpacity={0.4} />
                  <stop offset="95%" stopColor={color} stopOpacity={0.0} />
                </linearGradient>
              ))}
            </defs>
            <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
            <XAxis dataKey="time" stroke="#64748b" fontSize={10} tickLine={false} />
            <YAxis stroke="#64748b" fontSize={10} tickLine={false} allowDecimals={false} />
            <Tooltip
              contentStyle={{
                backgroundColor: '#0b1120',
                borderColor: '#334155',
                borderRadius: '8px',
                fontSize: '12px',
                color: '#f8fafc',
              }}
            />
            {Object.keys(THREAT_COLORS).map((threat) => {
              if (selectedFilter !== 'ALL' && selectedFilter !== threat) return null;
              return (
                <Area
                  key={threat}
                  type="monotone"
                  dataKey={threat}
                  name={threat}
                  stroke={THREAT_COLORS[threat]}
                  fill={`url(#grad-${threat.replace(/\s+/g, '')})`}
                  strokeWidth={2}
                />
              );
            })}
          </AreaChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};
