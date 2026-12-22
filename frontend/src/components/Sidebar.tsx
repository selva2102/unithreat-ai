import React from 'react';
import {
  LayoutDashboard,
  Bell,
  BarChart3,
  Flame,
  Globe2,
  Lock,
  Search,
  UploadCloud,
  Network,
  Cpu,
  Database,
  Repeat,
  Gauge,
  Workflow,
  Settings
} from 'lucide-react';

interface SidebarProps {
  currentPage: string;
  onSelectPage: (page: string) => void;
  alertCount: number;
}

export const Sidebar: React.FC<SidebarProps> = ({ currentPage, onSelectPage, alertCount }) => {
  const navItems = [
    { id: 'overview', label: 'Overview', icon: LayoutDashboard },
    { id: 'alerts', label: 'Live Alerts', icon: Bell, badge: alertCount },
    { id: 'traffic', label: 'Traffic Analytics', icon: BarChart3 },
    { id: 'threats', label: 'Threat Analytics', icon: Flame },
    { id: 'dns', label: 'DNS Intelligence', icon: Globe2 },
    { id: 'encrypted', label: 'Encrypted Traffic', icon: Lock },
    { id: 'recon', label: 'Reconnaissance', icon: Search },
    { id: 'exfiltration', label: 'Data Exfiltration', icon: UploadCloud },
    { id: 'network', label: 'Network Map', icon: Network },
    { id: 'models', label: 'AI Models', icon: Cpu },
    { id: 'dataset', label: 'Dataset', icon: Database },
    { id: 'replay', label: 'Replay Center', icon: Repeat },
    { id: 'benchmark', label: 'Throughput Benchmark', icon: Gauge },
    { id: 'architecture', label: 'Architecture', icon: Workflow },
    { id: 'settings', label: 'Settings', icon: Settings },
  ];

  return (
    <aside className="w-64 bg-[#0a0f1d] border-r border-slate-800/80 flex flex-col shrink-0 min-h-[calc(100vh-61px)]">
      <div className="p-4 space-y-1">
        <div className="text-[11px] font-semibold text-slate-500 uppercase tracking-wider px-3 mb-2">
          Security Operations
        </div>
        {navItems.slice(0, 9).map((item) => {
          const Icon = item.icon;
          const isActive = currentPage === item.id;
          return (
            <button
              key={item.id}
              onClick={() => onSelectPage(item.id)}
              className={`w-full flex items-center justify-between px-3 py-2 rounded-lg text-xs font-medium transition-colors ${
                isActive
                  ? 'bg-cyan-500/10 text-cyan-400 border border-cyan-500/30'
                  : 'text-slate-400 hover:bg-slate-800/50 hover:text-slate-200 border border-transparent'
              }`}
            >
              <div className="flex items-center space-x-2.5">
                <Icon className={`w-4 h-4 ${isActive ? 'text-cyan-400' : 'text-slate-400'}`} />
                <span>{item.label}</span>
              </div>
              {item.badge !== undefined && item.badge > 0 && (
                <span className={`text-[10px] px-1.5 py-0.5 rounded-full font-mono font-bold ${
                  isActive ? 'bg-cyan-500 text-slate-950' : 'bg-slate-800 text-slate-300'
                }`}>
                  {item.badge > 99 ? '99+' : item.badge}
                </span>
              )}
            </button>
          );
        })}

        <div className="text-[11px] font-semibold text-slate-500 uppercase tracking-wider px-3 pt-4 mb-2">
          Intelligence & Testing
        </div>
        {navItems.slice(9).map((item) => {
          const Icon = item.icon;
          const isActive = currentPage === item.id;
          return (
            <button
              key={item.id}
              onClick={() => onSelectPage(item.id)}
              className={`w-full flex items-center space-x-2.5 px-3 py-2 rounded-lg text-xs font-medium transition-colors ${
                isActive
                  ? 'bg-cyan-500/10 text-cyan-400 border border-cyan-500/30'
                  : 'text-slate-400 hover:bg-slate-800/50 hover:text-slate-200 border border-transparent'
              }`}
            >
              <Icon className={`w-4 h-4 ${isActive ? 'text-cyan-400' : 'text-slate-400'}`} />
              <span>{item.label}</span>
            </button>
          );
        })}
      </div>

      {/* Safety Notice Footer */}
      <div className="mt-auto p-4 border-t border-slate-800/60 bg-[#070b14]">
        <div className="rounded-lg p-2.5 bg-slate-900/60 border border-slate-800">
          <div className="flex items-center space-x-1.5 text-slate-300 text-xs font-medium mb-1">
            <span className="w-1.5 h-1.5 rounded-full bg-emerald-400"></span>
            <span>Enclave Security</span>
          </div>
          <p className="text-[11px] text-slate-400 leading-relaxed">
            Zero active probing. Decryption disabled. Hardware diode isolation active.
          </p>
        </div>
      </div>
    </aside>
  );
};
