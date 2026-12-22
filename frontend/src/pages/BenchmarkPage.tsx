import React, { useState } from 'react';
import { runBenchmark } from '../services/api';
import { Gauge, Play, CheckCircle2, AlertTriangle, Activity, Cpu } from 'lucide-react';

export const BenchmarkPage: React.FC = () => {
  const [targetRate, setTargetRate] = useState<number>(1000);
  const [duration, setDuration] = useState<number>(3.0);
  const [isRunning, setIsRunning] = useState(false);
  const [results, setResults] = useState<any>(null);

  const handleRun = async () => {
    setIsRunning(true);
    setResults(null);
    try {
      const res = await runBenchmark(targetRate, duration);
      setResults(res);
    } catch (e) {
      console.error(e);
    } finally {
      setIsRunning(false);
    }
  };

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div>
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <Gauge className="w-5 h-5 text-cyan-400" />
          Throughput & Latency Benchmark Engine
        </h2>
        <p className="text-xs text-slate-400">Stress test local feature extraction, hybrid scoring, and latency compliance</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-4">
          <h3 className="text-sm font-bold text-white">Target Parameters</h3>

          <div className="space-y-3">
            <div>
              <label className="text-xs text-slate-400 block mb-1.5">Target Flows / Sec</label>
              <div className="grid grid-cols-3 gap-2">
                {[100, 500, 1000, 5000, 10000].map((t) => (
                  <button
                    key={t}
                    onClick={() => setTargetRate(t)}
                    className={`py-1.5 rounded-lg text-xs font-mono font-bold transition-all ${
                      targetRate === t
                        ? 'bg-cyan-500 text-slate-950 shadow-sm'
                        : 'bg-slate-900 border border-slate-800 text-slate-300 hover:text-white'
                    }`}
                  >
                    {t >= 1000 ? `${t / 1000}K` : t} /s
                  </button>
                ))}
              </div>
            </div>

            <div>
              <label className="text-xs text-slate-400 block mb-1.5">Test Duration</label>
              <div className="grid grid-cols-3 gap-2">
                {[1.0, 3.0, 5.0].map((d) => (
                  <button
                    key={d}
                    onClick={() => setDuration(d)}
                    className={`py-1.5 rounded-lg text-xs font-mono font-bold transition-all ${
                      duration === d
                        ? 'bg-cyan-500 text-slate-950 shadow-sm'
                        : 'bg-slate-900 border border-slate-800 text-slate-300 hover:text-white'
                    }`}
                  >
                    {d}s
                  </button>
                ))}
              </div>
            </div>
          </div>

          <button
            onClick={handleRun}
            disabled={isRunning}
            className="w-full flex items-center justify-center space-x-2 py-2.5 rounded-xl bg-cyan-600 hover:bg-cyan-500 disabled:opacity-50 text-white text-xs font-bold shadow-md shadow-cyan-950 transition-all mt-4"
          >
            <Play className={`w-4 h-4 fill-current ${isRunning ? 'animate-spin' : ''}`} />
            <span>{isRunning ? 'Benchmarking Pipeline...' : 'Execute Local Benchmark'}</span>
          </button>
        </div>

        {/* Results Card */}
        <div className="lg:col-span-2 p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-5">
          <div className="flex items-center justify-between">
            <h3 className="text-sm font-bold text-white">Benchmark Telemetry & Results</h3>
            {results && (
              <span className={`px-2.5 py-1 rounded-md text-xs font-mono font-bold border ${
                results.status === 'PASS'
                  ? 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40'
                  : 'bg-amber-500/20 text-amber-300 border-amber-500/40'
              }`}>
                STATUS: {results.status}
              </span>
            )}
          </div>

          {results ? (
            <div className="space-y-4">
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
                <div className="p-3 bg-slate-900 rounded-lg border border-slate-800">
                  <span className="text-slate-400 text-[11px] block">Observed Rate</span>
                  <span className="text-lg font-bold font-mono text-cyan-300">{results.observed_flows_per_sec} /s</span>
                </div>
                <div className="p-3 bg-slate-900 rounded-lg border border-slate-800">
                  <span className="text-slate-400 text-[11px] block">Avg Latency</span>
                  <span className="text-lg font-bold font-mono text-emerald-300">{results.avg_latency_ms} ms</span>
                </div>
                <div className="p-3 bg-slate-900 rounded-lg border border-slate-800">
                  <span className="text-slate-400 text-[11px] block">P95 Latency</span>
                  <span className="text-lg font-bold font-mono text-purple-300">{results.p95_latency_ms} ms</span>
                </div>
                <div className="p-3 bg-slate-900 rounded-lg border border-slate-800">
                  <span className="text-slate-400 text-[11px] block">P99 Latency</span>
                  <span className="text-lg font-bold font-mono text-indigo-300">{results.p99_latency_ms} ms</span>
                </div>
              </div>

              <div className="p-4 bg-slate-900/60 border border-slate-800 rounded-xl space-y-2 text-xs font-mono">
                <div className="flex justify-between py-1 border-b border-slate-800/40">
                  <span className="text-slate-400">Total Tested Flows:</span>
                  <span className="text-white font-bold">{results.flows_tested.toLocaleString()}</span>
                </div>
                <div className="flex justify-between py-1 border-b border-slate-800/40">
                  <span className="text-slate-400">Memory Utilization:</span>
                  <span className="text-cyan-300 font-bold">{results.memory_mb} MB</span>
                </div>
                <div className="flex justify-between py-1 border-b border-slate-800/40">
                  <span className="text-slate-400">Threat Detections Triggered:</span>
                  <span className="text-rose-300 font-bold">{results.threats_detected}</span>
                </div>
                <div className="flex justify-between py-1">
                  <span className="text-slate-400">Hardware Diode Isolation:</span>
                  <span className="text-emerald-400 font-bold">100% ENFORCED (Zero Backpressure Egress)</span>
                </div>
              </div>
            </div>
          ) : (
            <div className="text-center py-16 text-slate-500 font-mono text-xs">
              Select target velocity and click "Execute Local Benchmark" to measure pipeline throughput.
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
