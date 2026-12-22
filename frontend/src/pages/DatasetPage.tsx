import React, { useEffect, useState } from 'react';
import { fetchDatasetInfo } from '../services/api';
import { Database, Download, RefreshCw, CheckCircle, FileSpreadsheet } from 'lucide-react';

export const DatasetPage: React.FC = () => {
  const [info, setInfo] = useState<any>(null);

  useEffect(() => {
    fetchDatasetInfo().then(setInfo).catch(() => {});
  }, []);

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h2 className="text-lg font-bold text-white flex items-center gap-2">
            <Database className="w-5 h-5 text-cyan-400" />
            Passive Telemetry Flow Dataset
          </h2>
          <p className="text-xs text-slate-400">Standardized training & evaluation multi-class flow dataset</p>
        </div>

        <div className="flex items-center space-x-2">
          <a
            href="/datasets/sample_flows/demo_flows.csv"
            download="demo_flows.csv"
            className="flex items-center space-x-1.5 px-3.5 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-white border border-slate-700"
          >
            <Download className="w-3.5 h-3.5" />
            <span>Download CSV</span>
          </a>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">Total Flow Records</span>
          <div className="text-2xl font-bold font-mono text-cyan-400 mt-1">{info?.total_records?.toLocaleString() || 4000}</div>
          <span className="text-[10px] text-slate-500">{info?.features_count || 20} tabular columns</span>
        </div>
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">Dataset Balance</span>
          <div className="text-2xl font-bold font-mono text-emerald-400 mt-1">50% Benign / 50% Attacks</div>
          <span className="text-[10px] text-slate-500">7 Threat Subclasses</span>
        </div>
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">Generation Method</span>
          <div className="text-sm font-bold text-white mt-1">Multi-Threat Telemetry Generator</div>
          <span className="text-[10px] text-cyan-400 font-mono">DEMO DATASET METRICS</span>
        </div>
      </div>

      {/* Class Distribution Grid */}
      <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-4">
        <h3 className="text-sm font-bold text-white">Class Breakdown</h3>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
          {info?.class_distribution?.map((item: any, idx: number) => (
            <div key={idx} className="p-3 bg-slate-900/60 border border-slate-800 rounded-lg">
              <span className="text-xs text-slate-400 font-medium">{item.name}</span>
              <div className="text-lg font-bold font-mono text-white mt-0.5">{item.count.toLocaleString()}</div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};
