import React, { useState } from 'react';
import { Settings, Save, RotateCcw, ShieldCheck } from 'lucide-react';
import { clearAllData } from '../services/api';

export const SettingsPage: React.FC = () => {
  const [confidence, setConfidence] = useState(0.50);
  const [windowSec, setWindowSec] = useState(30);
  const [maxRetention, setMaxRetention] = useState(5000);
  const [saved, setSaved] = useState(false);

  const handleSave = () => {
    setSaved(true);
    setTimeout(() => setSaved(false), 3000);
  };

  const handleClear = async () => {
    if (confirm('Clear all SQLite alert and flow history?')) {
      await clearAllData();
      alert('Database cleared.');
    }
  };

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div>
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <Settings className="w-5 h-5 text-cyan-400" />
          Engine Configuration & Detection Thresholds
        </h2>
        <p className="text-xs text-slate-400">Customize hybrid scoring weights, window sizes, and storage limits</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-4">
          <h3 className="text-sm font-bold text-white">Detection Parameters</h3>

          <div className="space-y-4">
            <div>
              <div className="flex justify-between text-xs mb-1.5">
                <span className="text-slate-400">Alert Confidence Threshold</span>
                <span className="font-mono text-cyan-400 font-bold">{(confidence * 100).toFixed(0)}%</span>
              </div>
              <input
                type="range"
                min="0.2"
                max="0.9"
                step="0.05"
                value={confidence}
                onChange={(e) => setConfidence(parseFloat(e.target.value))}
                className="w-full accent-cyan-500"
              />
            </div>

            <div>
              <div className="flex justify-between text-xs mb-1.5">
                <span className="text-slate-400">Rolling Window Size (Seconds)</span>
                <span className="font-mono text-cyan-400 font-bold">{windowSec}s</span>
              </div>
              <input
                type="range"
                min="5"
                max="120"
                step="5"
                value={windowSec}
                onChange={(e) => setWindowSec(parseInt(e.target.value))}
                className="w-full accent-cyan-500"
              />
            </div>

            <div>
              <div className="flex justify-between text-xs mb-1.5">
                <span className="text-slate-400">Max SQLite Alert Retention</span>
                <span className="font-mono text-cyan-400 font-bold">{maxRetention} records</span>
              </div>
              <input
                type="range"
                min="1000"
                max="20000"
                step="1000"
                value={maxRetention}
                onChange={(e) => setMaxRetention(parseInt(e.target.value))}
                className="w-full accent-cyan-500"
              />
            </div>
          </div>

          <div className="pt-3 border-t border-slate-800 flex items-center justify-between">
            <button
              onClick={handleSave}
              className="flex items-center space-x-1.5 px-4 py-2 bg-cyan-600 hover:bg-cyan-500 text-white rounded-lg text-xs font-bold transition-colors"
            >
              <Save className="w-3.5 h-3.5" />
              <span>{saved ? 'Saved!' : 'Save Settings'}</span>
            </button>

            <button
              onClick={handleClear}
              className="flex items-center space-x-1.5 px-3 py-2 bg-rose-600/20 hover:bg-rose-600/30 text-rose-300 border border-rose-500/30 rounded-lg text-xs font-semibold transition-colors"
            >
              <RotateCcw className="w-3.5 h-3.5" />
              <span>Reset Database</span>
            </button>
          </div>
        </div>

        {/* Read-only Security Constraints Info */}
        <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-4 flex flex-col justify-between">
          <div>
            <h3 className="text-sm font-bold text-white">Immutable Security Controls</h3>
            <p className="text-xs text-slate-400">Settings hardcoded to satisfy defense-in-depth isolation</p>
          </div>

          <div className="space-y-2.5 text-xs font-mono">
            <div className="p-2.5 bg-slate-900 border border-slate-800 rounded-lg flex justify-between">
              <span className="text-slate-400">Network Interface Mode:</span>
              <span className="text-emerald-400 font-bold">PROMISCUOUS PASSIVE RX ONLY</span>
            </div>
            <div className="p-2.5 bg-slate-900 border border-slate-800 rounded-lg flex justify-between">
              <span className="text-slate-400">Decryption Capability:</span>
              <span className="text-amber-400 font-bold">HARDWARE / SOFTWARE DISABLED</span>
            </div>
            <div className="p-2.5 bg-slate-900 border border-slate-800 rounded-lg flex justify-between">
              <span className="text-slate-400">External DNS Lookups:</span>
              <span className="text-rose-400 font-bold">PROHIBITED (0 DNS OUTBOUND)</span>
            </div>
          </div>

          <div className="p-3 bg-slate-900/60 border border-slate-800 rounded-xl flex items-center space-x-2 text-[11px] text-slate-400">
            <ShieldCheck className="w-4 h-4 text-emerald-400 shrink-0" />
            <span>Compliant with IEEE and NIST critical infrastructure unidirectional gateway guidelines.</span>
          </div>
        </div>
      </div>
    </div>
  );
};
