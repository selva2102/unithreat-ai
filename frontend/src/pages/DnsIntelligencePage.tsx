import React from 'react';
import { Globe2 } from 'lucide-react';
import { Alert } from '../types';

interface DnsIntelligencePageProps {
  alerts: Alert[];
}

export const DnsIntelligencePage: React.FC<DnsIntelligencePageProps> = ({ alerts }) => {
  const demoDomains = [
    { domain: 'google.com', entropy: 2.15, len: 10, dga: 0.02, tunnel: 0.01, status: 'BENIGN' },
    { domain: 'xj3k92jd8s8a7sd9.example.com', entropy: 4.72, len: 28, dga: 0.89, tunnel: 0.12, status: 'DGA SUSPICIOUS' },
    { domain: '7a9f82c418e90a1b82.tunnel.badactor.org', entropy: 4.88, len: 44, dga: 0.45, tunnel: 0.94, status: 'DNS TUNNEL' },
    { domain: 'cloudflare.com', entropy: 2.85, len: 14, dga: 0.05, tunnel: 0.02, status: 'BENIGN' },
    { domain: 'q98mzxk19al294nvk28.top', entropy: 4.65, len: 23, dga: 0.91, tunnel: 0.08, status: 'DGA SUSPICIOUS' },
  ];

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div>
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <Globe2 className="w-5 h-5 text-cyan-400" />
          DNS Metadata Intelligence (DGA & Tunnelling)
        </h2>
        <p className="text-xs text-slate-400">Passive inspection of character entropy, n-gram transitions, and subdomain length without external resolution</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">DNS Requests Analyzed</span>
          <div className="text-xl font-bold font-mono text-cyan-400 mt-1">Passively Mirrored</div>
          <span className="text-[10px] text-slate-500">Zero active recursive resolution</span>
        </div>
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">DGA Threats Flagged</span>
          <div className="text-xl font-bold font-mono text-amber-400 mt-1">
            {alerts.filter(a => a.threat_class === 'DGA').length}
          </div>
          <span className="text-[10px] text-slate-500">Character entropy &gt; 3.8 bits</span>
        </div>
        <div className="p-4 bg-[#0f172a] border border-slate-800 rounded-xl">
          <span className="text-xs text-slate-400">DNS Tunnels Detected</span>
          <div className="text-xl font-bold font-mono text-pink-400 mt-1">
            {alerts.filter(a => a.threat_class === 'DNS Tunnel').length}
          </div>
          <span className="text-[10px] text-slate-500">Deep base32/hex subdomains</span>
        </div>
      </div>

      <div className="bg-[#0f172a] border border-slate-800 rounded-xl overflow-hidden p-5 space-y-4">
        <h3 className="text-sm font-bold text-white">Passive Domain Inspection Telemetry</h3>
        <div className="overflow-x-auto">
          <table className="w-full text-xs font-mono">
            <thead>
              <tr className="border-b border-slate-800 text-slate-400 text-left bg-slate-900/60">
                <th className="py-2.5 px-3">Domain / Query Name</th>
                <th className="py-2.5 px-3">Character Entropy</th>
                <th className="py-2.5 px-3">Length</th>
                <th className="py-2.5 px-3">DGA Score</th>
                <th className="py-2.5 px-3">Tunnel Score</th>
                <th className="py-2.5 px-3">Classification</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/40">
              {demoDomains.map((d, i) => (
                <tr key={i} className="hover:bg-slate-800/30">
                  <td className="py-2.5 px-3 text-cyan-300 font-semibold">{d.domain}</td>
                  <td className="py-2.5 px-3 text-slate-300">{d.entropy} bits</td>
                  <td className="py-2.5 px-3 text-slate-400">{d.len} chars</td>
                  <td className="py-2.5 px-3 font-bold text-amber-400">{d.dga}</td>
                  <td className="py-2.5 px-3 font-bold text-pink-400">{d.tunnel}</td>
                  <td className="py-2.5 px-3">
                    <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                      d.status === 'BENIGN' ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/20' :
                      'bg-rose-500/10 text-rose-300 border border-rose-500/30'
                    }`}>
                      {d.status}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};
