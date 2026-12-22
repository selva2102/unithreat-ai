import React, { useEffect, useState } from 'react';
import { fetchTrafficAnalytics } from '../services/api';
import { ResponsiveContainer, PieChart, Pie, Cell, Tooltip } from 'recharts';
import { BarChart3, ArrowUpRight, ArrowDownLeft } from 'lucide-react';

export const TrafficAnalyticsPage: React.FC = () => {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    fetchTrafficAnalytics().then(setData).catch(() => {});
    const interval = setInterval(() => {
      fetchTrafficAnalytics().then(setData).catch(() => {});
    }, 2000);
    return () => clearInterval(interval);
  }, []);

  const COLORS = ['#06b6d4', '#8b5cf6', '#3b82f6', '#10b981', '#f59e0b', '#ef4444'];

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div>
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <BarChart3 className="w-5 h-5 text-cyan-400" />
          Passive Traffic Flow Analytics
        </h2>
        <p className="text-xs text-slate-400">Statistical aggregation of passively observed packet headers and entropy metrics</p>
      </div>

      {data && (
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
            <span className="text-xs text-slate-400">Source IP Entropy</span>
            <div className="text-xl font-bold font-mono text-cyan-400 mt-1">{data.global_stats?.src_entropy}</div>
            <span className="text-[10px] text-slate-500">Normal range: 0.70 - 0.95</span>
          </div>
          <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
            <span className="text-xs text-slate-400">Destination IP Entropy</span>
            <div className="text-xl font-bold font-mono text-purple-400 mt-1">{data.global_stats?.dst_entropy}</div>
            <span className="text-[10px] text-slate-500">Normal range: 0.60 - 0.90</span>
          </div>
          <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
            <span className="text-xs text-slate-400">Port Entropy</span>
            <div className="text-xl font-bold font-mono text-indigo-400 mt-1">{data.global_stats?.port_entropy}</div>
            <span className="text-[10px] text-slate-500">Service port dispersion</span>
          </div>
          <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
            <span className="text-xs text-slate-400">Flow Velocity</span>
            <div className="text-xl font-bold font-mono text-emerald-400 mt-1">{data.global_stats?.flows_per_sec} /s</div>
            <span className="text-[10px] text-slate-500">{data.global_stats?.bandwidth_mbps} Mbps active</span>
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-3">
          <h3 className="text-sm font-bold text-white flex items-center gap-2">
            <ArrowUpRight className="w-4 h-4 text-cyan-400" />
            Top Source Endpoints
          </h3>
          <div className="space-y-2">
            {data?.top_sources?.map((s: any, idx: number) => (
              <div key={idx} className="flex items-center justify-between text-xs font-mono py-1.5 border-b border-slate-800/40">
                <span className="text-cyan-300">{s.ip}</span>
                <span className="text-slate-400 font-bold">{s.count} flows</span>
              </div>
            ))}
          </div>
        </div>

        <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-3">
          <h3 className="text-sm font-bold text-white flex items-center gap-2">
            <ArrowDownLeft className="w-4 h-4 text-purple-400" />
            Top Destination Endpoints
          </h3>
          <div className="space-y-2">
            {data?.top_destinations?.map((d: any, idx: number) => (
              <div key={idx} className="flex items-center justify-between text-xs font-mono py-1.5 border-b border-slate-800/40">
                <span className="text-purple-300">{d.ip}</span>
                <span className="text-slate-400 font-bold">{d.count} flows</span>
              </div>
            ))}
          </div>
        </div>

        <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-3 flex flex-col justify-between">
          <h3 className="text-sm font-bold text-white">Observed Protocols</h3>
          <div className="h-56 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={data?.protocol_distribution || []}
                  cx="50%"
                  cy="50%"
                  innerRadius={45}
                  outerRadius={70}
                  dataKey="value"
                >
                  {data?.protocol_distribution?.map((entry: any, index: number) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip contentStyle={{ backgroundColor: '#0b1120', borderColor: '#334155', borderRadius: '8px' }} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>
    </div>
  );
};
