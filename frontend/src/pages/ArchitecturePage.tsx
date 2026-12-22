import React from 'react';
import { Workflow, Shield, Radio, Lock, Cpu, Database, Eye } from 'lucide-react';

export const ArchitecturePage: React.FC = () => {
  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div>
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <Workflow className="w-5 h-5 text-cyan-400" />
          Hardware Data Diode & Enclave Architecture
        </h2>
        <p className="text-xs text-slate-400">Physical optical isolation guaranteeing strictly zero return path into production infrastructure</p>
      </div>

      <div className="p-6 bg-[#0f172a] border border-slate-800 rounded-xl space-y-6">
        <h3 className="text-sm font-bold text-white uppercase tracking-wider">Unidirectional Enclave Pipeline Diagram</h3>

        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="p-4 bg-slate-900 border border-slate-800 rounded-xl space-y-2">
            <div className="p-2 w-fit rounded-lg bg-emerald-500/10 text-emerald-400">
              <Radio className="w-5 h-5" />
            </div>
            <h4 className="text-xs font-bold text-white">1. Monitored Network</h4>
            <p className="text-[11px] text-slate-400 leading-relaxed">
              Passive optical TAP / SPAN port mirroring internal SCADA & enterprise IP packets.
            </p>
          </div>

          <div className="p-4 bg-slate-900 border border-cyan-500/30 rounded-xl space-y-2 relative">
            <div className="p-2 w-fit rounded-lg bg-cyan-500/10 text-cyan-400">
              <Shield className="w-5 h-5" />
            </div>
            <h4 className="text-xs font-bold text-cyan-300">2. Hardware Data Diode</h4>
            <p className="text-[11px] text-slate-400 leading-relaxed">
              Physical single fiber strand transmission. Photodiode receiver with severed TX line. Zero reverse packets physically possible.
            </p>
          </div>

          <div className="p-4 bg-slate-900 border border-slate-800 rounded-xl space-y-2">
            <div className="p-2 w-fit rounded-lg bg-purple-500/10 text-purple-400">
              <Cpu className="w-5 h-5" />
            </div>
            <h4 className="text-xs font-bold text-white">3. Feature & AI Engine</h4>
            <p className="text-[11px] text-slate-400 leading-relaxed">
              Bounded memory state manager, 25-feature vector extractor, statistical Z-score detector, Random Forest, & Isolation Forest.
            </p>
          </div>

          <div className="p-4 bg-slate-900 border border-slate-800 rounded-xl space-y-2">
            <div className="p-2 w-fit rounded-lg bg-indigo-500/10 text-indigo-400">
              <Eye className="w-5 h-5" />
            </div>
            <h4 className="text-xs font-bold text-white">4. SOC Dashboard Enclave</h4>
            <p className="text-[11px] text-slate-400 leading-relaxed">
              Air-gapped isolated monitoring workstation displaying real-time explainable security telemetry.
            </p>
          </div>
        </div>

        {/* Safety Invariants Checklist */}
        <div className="p-4 bg-slate-900/60 border border-slate-800 rounded-xl space-y-3">
          <h4 className="text-xs font-bold text-slate-300 uppercase tracking-wider">Mandatory Security Invariants</h4>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-2.5 text-xs text-slate-300">
            <div className="flex items-center space-x-2">
              <span className="w-2 h-2 rounded-full bg-emerald-400"></span>
              <span>No inline blocking, reset injections, or TCP RST transmissions</span>
            </div>
            <div className="flex items-center space-x-2">
              <span className="w-2 h-2 rounded-full bg-emerald-400"></span>
              <span>No payload decryption of TLS / QUIC encrypted sessions</span>
            </div>
            <div className="flex items-center space-x-2">
              <span className="w-2 h-2 rounded-full bg-emerald-400"></span>
              <span>No active external DNS lookups or WHOIS probing</span>
            </div>
            <div className="flex items-center space-x-2">
              <span className="w-2 h-2 rounded-full bg-emerald-400"></span>
              <span>Bounded memory sliding windows with strict 600s TTL pruning</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};
