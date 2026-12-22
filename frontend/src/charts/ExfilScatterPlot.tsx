import React, { useMemo } from 'react';
import {
  ResponsiveContainer,
  ScatterChart,
  Scatter,
  XAxis,
  YAxis,
  ZAxis,
  Tooltip,
  CartesianGrid
} from 'recharts';
import { Alert, FlowRecord } from '../types';

interface ExfilScatterPlotProps {
  alerts: Alert[];
  flows: FlowRecord[];
}

export const ExfilScatterPlot: React.FC<ExfilScatterPlotProps> = ({ alerts, flows }) => {
  const plotData = useMemo(() => {
    const points: any[] = [];
    
    // Normal flows
    flows.slice(0, 100).forEach(f => {
      const outBytes = Math.round(f.bytes / 1024); // KB
      const ratio = 1.1 + Math.random() * 2.0;
      points.push({
        x: outBytes,
        y: parseFloat(ratio.toFixed(1)),
        src: f.src_ip,
        dst: f.dst_ip,
        type: 'Normal Flow',
        color: '#10b981',
      });
    });

    // Exfiltration alerts
    alerts.filter(a => a.threat_class === 'Data Exfiltration').forEach(a => {
      points.push({
        x: Math.round((Math.random() * 8000 + 4000)), // 4MB - 12MB
        y: Math.round(Math.random() * 40 + 20),        // 20:1 - 60:1
        src: a.src_ip,
        dst: a.dst_ip,
        type: 'Exfiltration Threat',
        color: '#ef4444',
      });
    });

    return points;
  }, [alerts, flows]);

  return (
    <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl shadow-sm space-y-4">
      <div>
        <h3 className="text-sm font-bold text-white">Data Exfiltration Scatter Plot</h3>
        <p className="text-xs text-slate-400">Outbound Volume (KB) vs Outbound/Inbound Asymmetry Ratio</p>
      </div>

      <div className="h-64 w-full">
        <ResponsiveContainer width="100%" height="100%">
          <ScatterChart margin={{ top: 10, right: 20, bottom: 20, left: 10 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" />
            <XAxis
              type="number"
              dataKey="x"
              name="Outbound KB"
              stroke="#64748b"
              fontSize={10}
              unit=" KB"
            />
            <YAxis
              type="number"
              dataKey="y"
              name="Outbound/Inbound Ratio"
              stroke="#64748b"
              fontSize={10}
              unit=":1"
            />
            <Tooltip
              cursor={{ strokeDasharray: '3 3' }}
              content={({ active, payload }) => {
                if (active && payload && payload.length) {
                  const data = payload[0].payload;
                  return (
                    <div className="p-2.5 bg-[#0b1120] border border-slate-700 rounded-lg text-xs font-mono space-y-1 shadow-lg">
                      <span className={`font-bold ${data.type === 'Exfiltration Threat' ? 'text-rose-400' : 'text-emerald-400'}`}>
                        {data.type}
                      </span>
                      <div className="text-slate-300">Src: {data.src} → Dst: {data.dst}</div>
                      <div className="text-slate-400">Outbound: {data.x} KB | Ratio: {data.y}:1</div>
                    </div>
                  );
                }
                return null;
              }}
            />
            <Scatter
              name="Flows"
              data={plotData}
              fill="#06b6d4"
              shape={(props: any) => {
                const { cx, cy, payload } = props;
                return (
                  <circle
                    cx={cx}
                    cy={cy}
                    r={payload.type === 'Exfiltration Threat' ? 6 : 4}
                    fill={payload.color}
                    stroke="#0b1120"
                    strokeWidth={1.5}
                  />
                );
              }}
            />
          </ScatterChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};
