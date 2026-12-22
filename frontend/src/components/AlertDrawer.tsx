import React from 'react';
import { X, ShieldAlert, Cpu, Activity, Lock, ExternalLink, Hash, Clock, ArrowRight } from 'lucide-react';
import { Alert } from '../types';

interface AlertDrawerProps {
  alert: Alert | null;
  onClose: () => void;
}

export const AlertDrawer: React.FC<AlertDrawerProps> = ({ alert, onClose }) => {
  if (!alert) return null;

  const getSeverityBadge = (sev: string) => {
    switch (sev) {
      case 'CRITICAL':
        return 'bg-rose-500/20 text-rose-300 border-rose-500/40';
      case 'HIGH':
        return 'bg-amber-500/20 text-amber-300 border-amber-500/40';
      case 'MEDIUM':
        return 'bg-yellow-500/20 text-yellow-300 border-yellow-500/40';
      default:
        return 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40';
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex justify-end bg-black/60 backdrop-blur-sm transition-opacity">
      <div className="w-full max-w-2xl bg-[#0b1120] border-l border-slate-800 h-full flex flex-col shadow-2xl overflow-y-auto">
        {/* Header */}
        <div className="p-6 border-b border-slate-800 flex items-center justify-between sticky top-0 bg-[#0b1120] z-10">
          <div className="flex items-center space-x-3">
            <div className="p-2 bg-rose-500/10 border border-rose-500/30 rounded-lg text-rose-400">
              <ShieldAlert className="w-6 h-6" />
            </div>
            <div>
              <div className="flex items-center space-x-2">
                <span className="text-xs font-mono text-cyan-400">{alert.alert_id}</span>
                <span className={`text-xs px-2 py-0.5 rounded-full border font-bold ${getSeverityBadge(alert.severity)}`}>
                  {alert.severity}
                </span>
              </div>
              <h2 className="text-lg font-bold text-white mt-0.5">
                {alert.threat_class}: <span className="text-slate-300 font-normal">{alert.threat_subtype}</span>
              </h2>
            </div>
          </div>
          <button
            onClick={onClose}
            className="p-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-400 hover:text-white transition-colors"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Content */}
        <div className="p-6 space-y-6">
          {/* Flow Metadata Banner */}
          <div className="bg-slate-900/80 border border-slate-800 rounded-xl p-4 space-y-3">
            <h3 className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Passively Observed Flow</h3>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-3 font-mono text-xs">
              <div>
                <span className="text-slate-400 block text-[10px]">SOURCE IP</span>
                <span className="text-cyan-300 font-bold">{alert.src_ip}</span>
                {alert.src_port && <span className="text-slate-400">:{alert.src_port}</span>}
              </div>
              <div>
                <span className="text-slate-400 block text-[10px]">DESTINATION IP</span>
                <span className="text-rose-300 font-bold">{alert.dst_ip}</span>
                {alert.dst_port && <span className="text-slate-400">:{alert.dst_port}</span>}
              </div>
              <div>
                <span className="text-slate-400 block text-[10px]">PROTOCOL</span>
                <span className="text-white">{alert.protocol}</span>
              </div>
              <div>
                <span className="text-slate-400 block text-[10px]">DETECTION LATENCY</span>
                <span className="text-emerald-400 font-bold">{alert.detection_latency_ms} ms</span>
              </div>
            </div>
          </div>

          {/* Explainable AI Evidence Cards (Why was this detected?) */}
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <h3 className="text-sm font-semibold text-white flex items-center gap-2">
                <Cpu className="w-4 h-4 text-cyan-400" />
                Explainable AI — Supporting Evidence
              </h3>
              <span className="text-xs font-mono text-slate-400">
                Confidence: <strong className="text-cyan-300">{(alert.confidence * 100).toFixed(0)}%</strong>
              </span>
            </div>

            <div className="space-y-2.5">
              {alert.supporting_evidence.map((ev, idx) => (
                <div key={idx} className="p-3.5 bg-slate-900/60 border border-slate-800 rounded-xl space-y-1.5">
                  <div className="flex items-center justify-between">
                    <span className="text-xs font-mono font-bold text-cyan-300">{ev.feature}</span>
                    {ev.deviation && (
                      <span className="text-xs font-mono px-2 py-0.5 rounded bg-rose-500/10 border border-rose-500/20 text-rose-300 font-bold">
                        {ev.deviation}
                      </span>
                    )}
                  </div>
                  <p className="text-xs text-slate-300 leading-relaxed">{ev.description || 'Observable anomaly in flow header metrics'}</p>
                  <div className="flex items-center gap-4 text-[11px] font-mono text-slate-400 pt-1">
                    <span>Observed: <strong className="text-slate-200">{String(ev.value)}</strong></span>
                    {ev.baseline !== undefined && (
                      <span>Baseline: <span className="text-slate-400">{String(ev.baseline)}</span></span>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Full Analytical Narrative */}
          {alert.explanation && (
            <div className="p-4 bg-slate-900/40 border border-slate-800/80 rounded-xl space-y-2">
              <h4 className="text-xs font-semibold text-slate-400 uppercase tracking-wider">Detection Narrative</h4>
              <pre className="text-xs text-slate-300 font-mono whitespace-pre-wrap leading-relaxed">
                {alert.explanation}
              </pre>
            </div>
          )}

          {/* Enclave Safe Compliance Notice */}
          <div className="p-3.5 bg-emerald-950/20 border border-emerald-500/20 rounded-xl flex items-start space-x-3">
            <Lock className="w-5 h-5 text-emerald-400 shrink-0 mt-0.5" />
            <div className="text-xs text-slate-300">
              <span className="font-semibold text-emerald-400 block mb-0.5">Passive Telemetry Guarantee</span>
              All features extracted exclusively from passively mirrored flow headers. No return packets sent, no external lookups performed, and no payload decrypted.
            </div>
          </div>
        </div>

        {/* Footer */}
        <div className="p-4 border-t border-slate-800 mt-auto flex justify-between items-center bg-[#0b1120]">
          <span className="text-xs font-mono text-slate-500">Model: {alert.model}</span>
          <button
            onClick={onClose}
            className="px-4 py-1.5 bg-slate-800 hover:bg-slate-700 text-slate-200 rounded-lg text-xs font-medium transition-colors"
          >
            Close
          </button>
        </div>
      </div>
    </div>
  );
};
