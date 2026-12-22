import React from 'react';
import { X, FileJson, FileSpreadsheet, FileText, Download, ShieldCheck } from 'lucide-react';

interface ExportModalProps {
  isOpen: boolean;
  onClose: () => void;
}

export const ExportModal: React.FC<ExportModalProps> = ({ isOpen, onClose }) => {
  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-sm p-4">
      <div className="bg-[#0f172a] border border-slate-800 rounded-2xl max-w-lg w-full p-6 shadow-2xl space-y-6">
        <div className="flex items-center justify-between border-b border-slate-800/80 pb-4">
          <div className="flex items-center space-x-2.5">
            <div className="p-2 rounded-lg bg-cyan-500/10 text-cyan-400">
              <Download className="w-5 h-5" />
            </div>
            <div>
              <h3 className="text-base font-bold text-white">Export Threat Telemetry</h3>
              <p className="text-xs text-slate-400">Download metadata reports and structured alerts</p>
            </div>
          </div>
          <button onClick={onClose} className="text-slate-400 hover:text-white">
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="space-y-3">
          <a
            href="/api/export/alerts/json"
            download="unithreat_alerts.json"
            className="flex items-center justify-between p-3.5 bg-slate-900 border border-slate-800 hover:border-cyan-500/40 rounded-xl transition-all group"
          >
            <div className="flex items-center space-x-3">
              <FileJson className="w-5 h-5 text-cyan-400" />
              <div>
                <span className="text-xs font-semibold text-white block">Alerts as JSON</span>
                <span className="text-[11px] text-slate-400">Complete raw threat records with Explainable AI cards</span>
              </div>
            </div>
            <Download className="w-4 h-4 text-slate-500 group-hover:text-cyan-400 transition-colors" />
          </a>

          <a
            href="/api/export/alerts/csv"
            download="unithreat_alerts.csv"
            className="flex items-center justify-between p-3.5 bg-slate-900 border border-slate-800 hover:border-cyan-500/40 rounded-xl transition-all group"
          >
            <div className="flex items-center space-x-3">
              <FileSpreadsheet className="w-5 h-5 text-emerald-400" />
              <div>
                <span className="text-xs font-semibold text-white block">Alerts as CSV</span>
                <span className="text-[11px] text-slate-400">Spreadsheet table for SOC reporting and compliance</span>
              </div>
            </div>
            <Download className="w-4 h-4 text-slate-500 group-hover:text-emerald-400 transition-colors" />
          </a>

          <a
            href="/api/export/report"
            download="unithreat_security_report.md"
            className="flex items-center justify-between p-3.5 bg-slate-900 border border-slate-800 hover:border-cyan-500/40 rounded-xl transition-all group"
          >
            <div className="flex items-center space-x-3">
              <FileText className="w-5 h-5 text-indigo-400" />
              <div>
                <span className="text-xs font-semibold text-white block">Detection Summary Report (Markdown)</span>
                <span className="text-[11px] text-slate-400">Executive summary of observed threats, baselines & latencies</span>
              </div>
            </div>
            <Download className="w-4 h-4 text-slate-500 group-hover:text-indigo-400 transition-colors" />
          </a>
        </div>

        <div className="p-3 bg-slate-900/50 border border-slate-800 rounded-xl flex items-center space-x-2 text-[11px] text-slate-400">
          <ShieldCheck className="w-4 h-4 text-emerald-400 shrink-0" />
          <span>Export contains only passive flow metadata and feature scores; zero packet payloads stored.</span>
        </div>
      </div>
    </div>
  );
};
