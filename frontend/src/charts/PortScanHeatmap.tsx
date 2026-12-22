import React, { useMemo } from 'react';
import { Alert, FlowRecord } from '../types';

interface PortScanHeatmapProps {
  alerts: Alert[];
  flows: FlowRecord[];
}

export const PortScanHeatmap: React.FC<PortScanHeatmapProps> = ({ alerts, flows }) => {
  const ports = [21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 1433, 3306, 3389, 8080];
  
  // Extract top sources
  const matrixData = useMemo(() => {
    const sourceMap: Record<string, Record<number, number>> = {};
    
    // Populate with flows & alerts
    const allItems = [...flows, ...alerts.map(a => ({ src_ip: a.src_ip, dst_port: a.dst_port || 80 }))];
    
    allItems.slice(0, 300).forEach(item => {
      const src = item.src_ip;
      const port = item.dst_port || 80;
      if (!src) return;
      
      if (!sourceMap[src]) {
        sourceMap[src] = {};
        ports.forEach(p => sourceMap[src][p] = 0);
      }
      if (ports.includes(port)) {
        sourceMap[src][port] = (sourceMap[src][port] || 0) + 1;
      }
    });

    const sources = Object.keys(sourceMap).slice(0, 8);
    return { sources, sourceMap };
  }, [alerts, flows]);

  const getColor = (count: number) => {
    if (count === 0) return 'bg-slate-900/60 border-slate-800/60 text-slate-700';
    if (count < 3) return 'bg-blue-950/80 border-blue-600/40 text-blue-300';
    if (count < 8) return 'bg-amber-950/80 border-amber-500/40 text-amber-300 font-bold';
    return 'bg-rose-600/80 border-rose-400 text-white font-bold animate-pulse';
  };

  return (
    <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl shadow-sm space-y-4">
      <div>
        <h3 className="text-sm font-bold text-white">Reconnaissance Heatmap: Source IP × Destination Port</h3>
        <p className="text-xs text-slate-400">Passively aggregated fan-out probing density matrix</p>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full text-xs font-mono">
          <thead>
            <tr>
              <th className="text-left text-slate-400 py-2 px-3 bg-slate-900/40 rounded-l">Source IP</th>
              {ports.map((p) => (
                <th key={p} className="text-center text-slate-400 py-2 px-2 bg-slate-900/40">{p}</th>
              ))}
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800/40">
            {matrixData.sources.length === 0 ? (
              <tr>
                <td colSpan={ports.length + 1} className="text-center py-6 text-slate-500 font-mono">
                  No scanning traffic currently recorded.
                </td>
              </tr>
            ) : (
              matrixData.sources.map((src) => (
                <tr key={src}>
                  <td className="py-2 px-3 text-cyan-300 font-semibold truncate max-w-[160px]">{src}</td>
                  {ports.map((port) => {
                    const count = matrixData.sourceMap[src]?.[port] || 0;
                    return (
                      <td key={port} className="py-1 px-1 text-center">
                        <div className={`py-1 rounded border text-[10px] ${getColor(count)}`}>
                          {count > 0 ? count : '-'}
                        </div>
                      </td>
                    );
                  })}
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
};
