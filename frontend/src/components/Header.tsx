import React from 'react';
import { Shield, Radio, Lock, Activity, Play, Square, Download, CheckCircle2 } from 'lucide-react';
import { DemoStatus, SystemMetrics } from '../types';
import * as api from '../services/api';

interface HeaderProps {
  metrics: SystemMetrics;
  demoStatus: DemoStatus;
  isConnected: boolean;
  onOpenExport: () => void;
  onNavigate: (page: string) => void;
}

export const Header: React.FC<HeaderProps> = ({
  metrics,
  demoStatus,
  isConnected,
  onOpenExport,
  onNavigate,
}) => {
  const handleToggleDemo = async () => {
    if (demoStatus.active) {
      await api.stopDemo();
    } else {
      await api.startDemo();
      onNavigate('overview');
    }
  };

  return (
    <header className="bg-[#0b1120] border-b border-slate-800/80 px-6 py-3 sticky top-0 z-40">
      <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-3">
        {/* Logo and System Title */}
        <div className="flex items-center space-x-3">
          <div className="p-2 bg-cyan-500/10 border border-cyan-500/30 rounded-lg flex items-center justify-center text-cyan-400 shadow-sm shadow-cyan-950">
            <Shield className="w-6 h-6 text-cyan-400" />
          </div>
          <div>
            <div className="flex items-center space-x-2">
              <h1 className="text-xl font-bold tracking-tight text-white flex items-center gap-2">
                UniThreat <span className="text-cyan-400 font-mono">AI</span>
              </h1>
              <span className="text-xs px-2 py-0.5 rounded-full bg-slate-800 border border-slate-700 text-slate-400 font-medium">
                v1.0 Enclave
              </span>
            </div>
            <p className="text-xs text-slate-400 font-medium">
              AI-Based Defensive Threat Detection in Unidirectional Passive IP Traffic
            </p>
          </div>
        </div>

        {/* Safety Badges (Enforced Read-Only Guarantees) */}
        <div className="flex flex-wrap items-center gap-2">
          {/* Read Only Status Badge */}
          <div className="flex items-center space-x-2 px-3 py-1 bg-emerald-950/40 border border-emerald-500/30 rounded-md">
            <span className="relative flex h-2 w-2">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-emerald-400 opacity-75"></span>
              <span className="relative inline-flex rounded-full h-2 w-2 bg-emerald-500"></span>
            </span>
            <span className="text-xs font-semibold text-emerald-400 tracking-wider">
              READ-ONLY OBSERVATION MODE
            </span>
          </div>

          {/* No Return Path Badge */}
          <div className="flex items-center space-x-1.5 px-2.5 py-1 bg-slate-900 border border-slate-800 rounded-md text-xs font-mono text-slate-300">
            <Radio className="w-3.5 h-3.5 text-cyan-400" />
            <span className="text-slate-400">Data Path:</span>
            <span className="font-semibold text-slate-200">1-WAY TAP</span>
          </div>

          {/* Decryption Disabled Badge */}
          <div className="flex items-center space-x-1.5 px-2.5 py-1 bg-slate-900 border border-slate-800 rounded-md text-xs font-mono text-slate-300">
            <Lock className="w-3.5 h-3.5 text-amber-400" />
            <span className="text-slate-400">Payload Decryption:</span>
            <span className="font-semibold text-amber-300">DISABLED</span>
          </div>

          {/* WS Connectivity Status */}
          <div className="flex items-center space-x-1.5 px-2.5 py-1 bg-slate-900/80 border border-slate-800 rounded-md text-xs">
            <Activity className={`w-3.5 h-3.5 ${isConnected ? 'text-emerald-400' : 'text-rose-400'}`} />
            <span className={isConnected ? 'text-slate-300' : 'text-rose-300'}>
              {isConnected ? 'Live Telemetry' : 'Reconnecting...'}
            </span>
          </div>
        </div>

        {/* Action Controls */}
        <div className="flex items-center space-x-2">
          {/* Demo Button */}
          <button
            onClick={handleToggleDemo}
            className={`flex items-center space-x-1.5 px-3.5 py-1.5 rounded-lg text-xs font-medium transition-all ${
              demoStatus.active
                ? 'bg-rose-500/20 border border-rose-500/40 text-rose-300 hover:bg-rose-500/30'
                : 'bg-cyan-600 hover:bg-cyan-500 text-white shadow-sm shadow-cyan-900'
            }`}
          >
            {demoStatus.active ? <Square className="w-3.5 h-3.5 fill-current" /> : <Play className="w-3.5 h-3.5 fill-current" />}
            <span>{demoStatus.active ? 'Stop Demo' : 'Start Demo'}</span>
          </button>

          {/* Export Button */}
          <button
            onClick={onOpenExport}
            className="flex items-center space-x-1.5 px-3 py-1.5 rounded-lg text-xs font-medium bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 transition-colors"
          >
            <Download className="w-3.5 h-3.5" />
            <span>Export Data</span>
          </button>
        </div>
      </div>

      {/* Live Demo Banner Bar if active */}
      {demoStatus.active && (
        <div className="mt-2.5 bg-gradient-to-r from-cyan-950/80 via-slate-900 to-indigo-950/80 border border-cyan-500/40 rounded-lg p-2.5 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <span className="px-2 py-0.5 bg-cyan-500 text-slate-950 font-bold text-[10px] rounded uppercase tracking-wider">
              DEMO STAGE {(demoStatus.stage_index ?? 0) + 1}/{demoStatus.total_stages ?? 8}
            </span>
            <div>
              <span className="text-xs font-semibold text-white mr-2">{demoStatus.stage_name}</span>
              <span className="text-xs text-slate-400 hidden md:inline">{demoStatus.description}</span>
            </div>
          </div>
          <div className="flex items-center space-x-2 text-xs font-mono text-cyan-300">
            <span>{demoStatus.stage_elapsed_sec}s / {demoStatus.stage_total_sec}s</span>
          </div>
        </div>
      )}
    </header>
  );
};
