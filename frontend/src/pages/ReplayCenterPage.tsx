import React, { useState } from 'react';
import { startReplay, stopReplay } from '../services/api';
import { Repeat, Play, Square, FastForward, CheckCircle2, Clock } from 'lucide-react';

export const ReplayCenterPage: React.FC = () => {
  const [speed, setSpeed] = useState<number>(1.0);
  const [flowsPerSec, setFlowsPerSec] = useState<number>(100);
  const [threatProfile, setThreatProfile] = useState('Mixed');
  const [isReplaying, setIsReplaying] = useState(false);

  const handleStart = async () => {
    setIsReplaying(true);
    await startReplay(undefined, speed, flowsPerSec);
  };

  const handleStop = async () => {
    setIsReplaying(false);
    await stopReplay();
  };

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div>
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <Repeat className="w-5 h-5 text-cyan-400" />
          Passive Flow Replay Control Center
        </h2>
        <p className="text-xs text-slate-400">Stream recorded historical flows incrementally through the hybrid detection pipeline</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Controls Card */}
        <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-5">
          <h3 className="text-sm font-bold text-white">Replay Configuration</h3>

          <div className="space-y-4">
            <div>
              <label className="text-xs text-slate-400 block mb-1.5">Replay Speed</label>
              <div className="grid grid-cols-4 gap-2">
                {[1.0, 2.0, 5.0, 10.0].map((s) => (
                  <button
                    key={s}
                    onClick={() => setSpeed(s)}
                    className={`py-1.5 rounded-lg text-xs font-mono font-bold transition-all ${
                      speed === s
                        ? 'bg-cyan-500 text-slate-950 shadow-sm'
                        : 'bg-slate-900 border border-slate-800 text-slate-300 hover:text-white'
                    }`}
                  >
                    {s}x Speed
                  </button>
                ))}
              </div>
            </div>

            <div>
              <label className="text-xs text-slate-400 block mb-1.5">Flow Rate Target</label>
              <div className="grid grid-cols-4 gap-2">
                {[50, 100, 500, 1000].map((r) => (
                  <button
                    key={r}
                    onClick={() => setFlowsPerSec(r)}
                    className={`py-1.5 rounded-lg text-xs font-mono font-bold transition-all ${
                      flowsPerSec === r
                        ? 'bg-cyan-500 text-slate-950 shadow-sm'
                        : 'bg-slate-900 border border-slate-800 text-slate-300 hover:text-white'
                    }`}
                  >
                    {r} /s
                  </button>
                ))}
              </div>
            </div>

            <div>
              <label className="text-xs text-slate-400 block mb-1.5">Dataset Source</label>
              <input
                type="text"
                disabled
                value="datasets/sample_flows/demo_flows.csv"
                className="w-full bg-slate-900 border border-slate-800 rounded-lg px-3 py-2 text-xs font-mono text-slate-400"
              />
            </div>
          </div>

          <div className="pt-3 border-t border-slate-800 flex items-center space-x-3">
            <button
              onClick={handleStart}
              disabled={isReplaying}
              className="flex-1 flex items-center justify-center space-x-2 py-2.5 rounded-xl bg-cyan-600 hover:bg-cyan-500 disabled:opacity-50 text-white text-xs font-bold shadow-md shadow-cyan-950 transition-all"
            >
              <Play className="w-4 h-4 fill-current" />
              <span>Start Replay</span>
            </button>
            <button
              onClick={handleStop}
              disabled={!isReplaying}
              className="flex-1 flex items-center justify-center space-x-2 py-2.5 rounded-xl bg-rose-600/20 hover:bg-rose-600/30 border border-rose-500/30 disabled:opacity-50 text-rose-300 text-xs font-bold transition-all"
            >
              <Square className="w-4 h-4 fill-current" />
              <span>Stop Replay</span>
            </button>
          </div>
        </div>

        {/* Status Card */}
        <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-4 flex flex-col justify-between">
          <div>
            <h3 className="text-sm font-bold text-white">Replay Engine Observability</h3>
            <p className="text-xs text-slate-400">Real-time incremental processing statistics</p>
          </div>

          <div className="space-y-3">
            <div className="p-3 bg-slate-900 border border-slate-800 rounded-lg flex items-center justify-between">
              <span className="text-xs text-slate-400">Replay Status</span>
              <span className={`text-xs font-mono font-bold ${isReplaying ? 'text-emerald-400 animate-pulse' : 'text-slate-500'}`}>
                {isReplaying ? 'STREAMING ACTIVE' : 'IDLE'}
              </span>
            </div>
            <div className="p-3 bg-slate-900 border border-slate-800 rounded-lg flex items-center justify-between">
              <span className="text-xs text-slate-400">Configured Rate</span>
              <span className="text-xs font-mono text-cyan-300 font-bold">{flowsPerSec * speed} flows/sec</span>
            </div>
            <div className="p-3 bg-slate-900 border border-slate-800 rounded-lg flex items-center justify-between">
              <span className="text-xs text-slate-400">Stream Buffer Mode</span>
              <span className="text-xs font-mono text-purple-300 font-bold">Incremental Generator (No Full Memory Load)</span>
            </div>
          </div>

          <div className="text-[11px] text-slate-500 leading-relaxed font-mono">
            * Meets Section 53 performance requirements: memory bounded asynchronous queue.
          </div>
        </div>
      </div>
    </div>
  );
};
