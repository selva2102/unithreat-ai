import React from 'react';
import { UploadCloud } from 'lucide-react';
import { ExfilScatterPlot } from '../charts/ExfilScatterPlot';
import { Alert, FlowRecord } from '../types';

interface ExfiltrationPageProps {
  alerts: Alert[];
  flows: FlowRecord[];
}

export const ExfiltrationPage: React.FC<ExfiltrationPageProps> = ({ alerts, flows }) => {
  const exfilAlerts = alerts.filter(a => a.threat_class === 'Data Exfiltration');

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div>
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <UploadCloud className="w-5 h-5 text-cyan-400" />
          Data Exfiltration Telemetry
        </h2>
        <p className="text-xs text-slate-400">Detecting asymmetric outbound data bursts and unauthorized rare destination transfers</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">Exfiltration Events</span>
          <div className="text-xl font-bold font-mono text-cyan-400 mt-1">{exfilAlerts.length}</div>
          <span className="text-[10px] text-slate-500">Severe volume asymmetries</span>
        </div>
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">Trigger Threshold</span>
          <div className="text-xl font-bold font-mono text-purple-400 mt-1">&gt; 15:1 Ratio</div>
          <span className="text-[10px] text-slate-500">Outbound bytes vs Inbound bytes</span>
        </div>
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">Rare Endpoint Flagging</span>
          <div className="text-xl font-bold font-mono text-rose-400 mt-1">203.0.113.99</div>
          <span className="text-[10px] text-slate-500">Unrecognized external drop host</span>
        </div>
      </div>

      <ExfilScatterPlot alerts={alerts} flows={flows} />
    </div>
  );
};
