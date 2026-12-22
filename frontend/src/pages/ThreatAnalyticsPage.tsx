import React, { useEffect, useState } from 'react';
import { fetchThreatAnalytics } from '../services/api';
import { Shield, Zap, Radio, Globe, Lock, Search, UploadCloud } from 'lucide-react';

export const ThreatAnalyticsPage: React.FC = () => {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    fetchThreatAnalytics().then(setData).catch(() => {});
    const interval = setInterval(() => {
      fetchThreatAnalytics().then(setData).catch(() => {});
    }, 2500);
    return () => clearInterval(interval);
  }, []);

  const threatEngines = [
    {
      name: 'Volumetric & Protocol DDoS',
      icon: Zap,
      count: data?.threat_counts?.['DDoS'] || 0,
      description: 'SYN Floods, UDP Amplification, and Spoofed-Source Velocity surges.',
      signals: ['syn_rate > 25/s', 'syn_ack_ratio > 8:1', 'source_ip_entropy drop'],
      color: 'text-rose-400 border-rose-500/30 bg-rose-500/10'
    },
    {
      name: 'Botnet C2 Beaconing',
      icon: Radio,
      count: data?.threat_counts?.['Botnet C2'] || 0,
      description: 'Automated periodic heartbeat communications with constant inter-arrival timing.',
      signals: ['periodicity_score > 0.65', 'CV < 0.15', 'Mean interval ~30s'],
      color: 'text-amber-400 border-amber-500/30 bg-amber-500/10'
    },
    {
      name: 'DGA Domain Detection',
      icon: Globe,
      count: data?.threat_counts?.['DGA'] || 0,
      description: 'Pseudo-random domain queries generated algorithmically by malware droppers.',
      signals: ['character_entropy > 3.8', 'digit_ratio > 0.15', 'ngram_score < 0.25'],
      color: 'text-yellow-400 border-yellow-500/30 bg-yellow-500/10'
    },
    {
      name: 'DNS Tunnelling',
      icon: Shield,
      count: data?.threat_counts?.['DNS Tunnel'] || 0,
      description: 'Subdomain data exfiltration encoding base32/hex payload inside TXT queries.',
      signals: ['query_length > 45', 'subdomain_depth >= 2', 'txt_record_ratio > 0.50'],
      color: 'text-pink-400 border-pink-500/30 bg-pink-500/10'
    },
    {
      name: 'Reconnaissance / Port Scanning',
      icon: Search,
      count: data?.threat_counts?.['Reconnaissance'] || 0,
      description: 'Horizontal subnet sweeps and vertical multi-port enumeration.',
      signals: ['fanout_rate > 15/s', 'unique_destinations >= 5', 'horizontal_scan_score > 0.50'],
      color: 'text-blue-400 border-blue-500/30 bg-blue-500/10'
    },
    {
      name: 'Data Exfiltration',
      icon: UploadCloud,
      count: data?.threat_counts?.['Data Exfiltration'] || 0,
      description: 'Anomalous multi-megabyte outbound transmission to rare external destinations.',
      signals: ['outbound_bytes > 500KB', 'outbound/inbound ratio > 15:1', 'rare_destination == true'],
      color: 'text-cyan-400 border-cyan-500/30 bg-cyan-500/10'
    },
    {
      name: 'Encrypted Session Anomalies',
      icon: Lock,
      count: data?.threat_counts?.['Encrypted Malware'] || 0,
      description: 'Passive JA3/JA4 fingerprinting and TLS burst/timing analysis without decryption.',
      signals: ['known_malware_ja3 match', 'packet_size_mean > 1200', 'TLS1.0/SSLv3 deprecation'],
      color: 'text-purple-400 border-purple-500/30 bg-purple-500/10'
    }
  ];

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div>
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <Shield className="w-5 h-5 text-cyan-400" />
          Threat Detection Engines Overview
        </h2>
        <p className="text-xs text-slate-400">Six primary defensive cybersecurity classifiers powered by passive telemetry</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {threatEngines.map((engine, idx) => {
          const Icon = engine.icon;
          return (
            <div key={idx} className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-4 shadow-sm flex flex-col justify-between">
              <div className="space-y-2">
                <div className="flex items-center justify-between">
                  <div className={`p-2 rounded-lg border ${engine.color}`}>
                    <Icon className="w-5 h-5" />
                  </div>
                  <span className="text-xl font-bold font-mono text-white">{engine.count}</span>
                </div>
                <h3 className="text-sm font-bold text-white">{engine.name}</h3>
                <p className="text-xs text-slate-400 leading-relaxed">{engine.description}</p>
              </div>

              <div className="space-y-1.5 pt-3 border-t border-slate-800/60">
                <span className="text-[10px] font-semibold text-slate-500 uppercase tracking-wider block">Passive Indicators</span>
                {engine.signals.map((sig, sIdx) => (
                  <div key={sIdx} className="text-[11px] font-mono text-slate-300 bg-slate-900/60 px-2 py-1 rounded border border-slate-800">
                    {sig}
                  </div>
                ))}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};
