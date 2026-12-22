import React from 'react';
import { Search } from 'lucide-react';
import { PortScanHeatmap } from '../charts/PortScanHeatmap';
import { Alert, FlowRecord } from '../types';

interface ReconnaissancePageProps {
  alerts: Alert[];
  flows: FlowRecord[];
}

export const ReconnaissancePage: React.FC<ReconnaissancePageProps> = ({ alerts, flows }) => {
  const reconAlerts = alerts.filter(a => a.threat_class === 'Reconnaissance');

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div>
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <Search className="w-5 h-5 text-blue-400" />
          Reconnaissance & Fan-Out Port Scan Analytics
        </h2>
        <p className="text-xs text-slate-400">Detecting horizontal subnet scans, vertical port sweeps, and SYN enumeration</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">Scanning Incidents</span>
          <div className="text-xl font-bold font-mono text-blue-400 mt-1">{reconAlerts.length}</div>
          <span className="text-[10px] text-slate-500">Horizontal & Vertical sweeps</span>
        </div>
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">Primary Scanning Vector</span>
          <div className="text-xl font-bold font-mono text-amber-400 mt-1">TCP SYN Fan-Out</div>
          <span className="text-[10px] text-slate-500">Subnet sweep target 10.10.5.0/24</span>
        </div>
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">Top Scanning Host</span>
          <div className="text-xl font-bold font-mono text-rose-400 mt-1">10.10.5.20</div>
          <span className="text-[10px] text-slate-500">High connection attempt rate</span>
        </div>
      </div>

      <PortScanHeatmap alerts={alerts} flows={flows} />
    </div>
  );
};
