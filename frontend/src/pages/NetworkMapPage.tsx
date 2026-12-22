import React from 'react';
import { Network } from 'lucide-react';
import { NetworkTopologyCanvas } from '../charts/NetworkTopologyCanvas';
import { Alert, FlowRecord } from '../types';

interface NetworkMapPageProps {
  alerts: Alert[];
  flows: FlowRecord[];
}

export const NetworkMapPage: React.FC<NetworkMapPageProps> = ({ alerts, flows }) => {
  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div>
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <Network className="w-5 h-5 text-cyan-400" />
          Passively Observed Network Topology Map
        </h2>
        <p className="text-xs text-slate-400">One-way relational mapping of internal origins communicating with external targets</p>
      </div>

      <NetworkTopologyCanvas alerts={alerts} flows={flows} />
    </div>
  );
};
