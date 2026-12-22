import React, { useRef, useEffect } from 'react';
import { Alert, FlowRecord } from '../types';

interface NetworkTopologyProps {
  alerts: Alert[];
  flows: FlowRecord[];
}

export const NetworkTopologyCanvas: React.FC<NetworkTopologyProps> = ({ alerts, flows }) => {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const width = canvas.width;
    const height = canvas.height;
    ctx.clearRect(0, 0, width, height);

    // Internal sources (Left column)
    const internalNodes = [
      { id: '10.10.1.25', x: 90, y: 70, label: 'Host 10.10.1.25' },
      { id: '10.10.2.88', x: 90, y: 130, label: 'Host 10.10.2.88' },
      { id: '10.10.5.20', x: 90, y: 190, label: 'Scanner 10.10.5.20' },
      { id: '10.10.3.15', x: 90, y: 250, label: 'Workstation 10.10.3.15' },
      { id: '10.10.1.45', x: 90, y: 310, label: 'Host 10.10.1.45' },
    ];

    // External destinations (Right column)
    const externalNodes = [
      { id: '10.20.1.50', x: width - 110, y: 70, label: 'Gateway 10.20.1.50' },
      { id: '198.51.100.88', x: width - 110, y: 130, label: 'C2 Host 198.51.100.88' },
      { id: '203.0.113.99', x: width - 110, y: 190, label: 'Drop Target 203.0.113.99' },
      { id: '8.8.8.8', x: width - 110, y: 250, label: 'DNS 8.8.8.8' },
      { id: '10.10.5.100', x: width - 110, y: 310, label: 'Internal Target .100' },
    ];

    // Draw Edges
    const suspiciousSrcs = new Set(alerts.map(a => a.src_ip));

    internalNodes.forEach((srcNode, idx) => {
      const dstNode = externalNodes[idx % externalNodes.length];
      const isSuspicious = suspiciousSrcs.has(srcNode.id);

      ctx.beginPath();
      ctx.moveTo(srcNode.x, srcNode.y);
      ctx.bezierCurveTo(width / 2, srcNode.y, width / 2, dstNode.y, dstNode.x, dstNode.y);
      
      ctx.strokeStyle = isSuspicious ? 'rgba(239, 68, 68, 0.7)' : 'rgba(6, 182, 212, 0.3)';
      ctx.lineWidth = isSuspicious ? 3 : 1.5;
      ctx.stroke();

      // Flow particle animation
      const midX = width / 2;
      const midY = (srcNode.y + dstNode.y) / 2;
      ctx.fillStyle = isSuspicious ? '#ef4444' : '#06b6d4';
      ctx.beginPath();
      ctx.arc(midX, midY, isSuspicious ? 4 : 2.5, 0, Math.PI * 2);
      ctx.fill();
    });

    // Draw Nodes
    const drawNode = (node: { x: number; y: number; label: string; id: string }, isInternal: boolean) => {
      const isThreat = suspiciousSrcs.has(node.id);
      
      ctx.beginPath();
      ctx.arc(node.x, node.y, 8, 0, Math.PI * 2);
      ctx.fillStyle = isThreat ? '#ef4444' : isInternal ? '#06b6d4' : '#8b5cf6';
      ctx.fill();
      ctx.strokeStyle = '#0b1120';
      ctx.lineWidth = 2;
      ctx.stroke();

      ctx.font = '11px JetBrains Mono, monospace';
      ctx.fillStyle = '#cbd5e1';
      ctx.textAlign = isInternal ? 'right' : 'left';
      ctx.fillText(node.label, isInternal ? node.x - 14 : node.x + 14, node.y + 4);
    };

    internalNodes.forEach(n => drawNode(n, true));
    externalNodes.forEach(n => drawNode(n, false));

  }, [alerts, flows]);

  return (
    <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl shadow-sm space-y-3">
      <div className="flex items-center justify-between">
        <div>
          <h3 className="text-sm font-bold text-white">Network Relationship Topology</h3>
          <p className="text-xs text-slate-400">Passively observed source-to-destination flow sessions</p>
        </div>
        <div className="px-3 py-1 bg-slate-900 border border-slate-800 rounded-md text-[11px] font-mono text-cyan-400">
          OBSERVED RELATIONSHIP — NOT ACTIVE SCANNING
        </div>
      </div>

      <div className="w-full bg-[#080d1a] border border-slate-800/80 rounded-xl p-2 flex justify-center">
        <canvas ref={canvasRef} width={680} height={380} className="w-full max-w-[680px] h-[380px]" />
      </div>
      <div className="flex items-center justify-center gap-6 text-xs text-slate-400">
        <div className="flex items-center gap-2">
          <span className="w-3 h-3 rounded-full bg-cyan-400 inline-block"></span>
          <span>Internal Sources</span>
        </div>
        <div className="flex items-center gap-2">
          <span className="w-3 h-3 rounded-full bg-purple-400 inline-block"></span>
          <span>Observed Destinations</span>
        </div>
        <div className="flex items-center gap-2">
          <span className="w-3 h-3 rounded-full bg-rose-500 inline-block"></span>
          <span>Flagged Threat Endpoints</span>
        </div>
      </div>
    </div>
  );
};
