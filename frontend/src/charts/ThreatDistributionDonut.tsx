import React from 'react';
import { ResponsiveContainer, PieChart, Pie, Cell, Tooltip, Legend } from 'recharts';

interface ThreatDistributionProps {
  distribution: { name: string; value: number }[];
}

const COLORS: Record<string, string> = {
  'DDoS': '#ef4444',
  'Botnet C2': '#f97316',
  'DGA': '#eab308',
  'DNS Tunnel': '#ec4899',
  'Encrypted Malware': '#8b5cf6',
  'Reconnaissance': '#3b82f6',
  'Data Exfiltration': '#06b6d4',
  'Benign': '#10b981'
};

export const ThreatDistributionDonut: React.FC<ThreatDistributionProps> = ({ distribution }) => {
  const total = distribution.reduce((sum, item) => sum + item.value, 0);
  const validData = distribution.filter((d) => d.value > 0);

  return (
    <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl shadow-sm flex flex-col justify-between">
      <div>
        <h3 className="text-sm font-bold text-white">Threat Distribution</h3>
        <p className="text-xs text-slate-400">Classified threat vectors in active stream</p>
      </div>

      <div className="h-64 w-full flex items-center justify-center relative">
        {total === 0 ? (
          <div className="text-xs text-slate-500 font-mono">No threats detected (Monitoring baseline)</div>
        ) : (
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie
                data={validData}
                cx="50%"
                cy="50%"
                innerRadius={55}
                outerRadius={80}
                paddingAngle={3}
                dataKey="value"
              >
                {validData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[entry.name] || '#64748b'} stroke="#0f172a" strokeWidth={2} />
                ))}
              </Pie>
              <Tooltip
                contentStyle={{
                  backgroundColor: '#0b1120',
                  borderColor: '#334155',
                  borderRadius: '8px',
                  fontSize: '12px',
                  color: '#f8fafc',
                }}
              />
              <Legend
                formatter={(val) => <span className="text-[11px] text-slate-300 font-medium">{val}</span>}
                layout="horizontal"
                verticalAlign="bottom"
                align="center"
              />
            </PieChart>
          </ResponsiveContainer>
        )}
      </div>
    </div>
  );
};
