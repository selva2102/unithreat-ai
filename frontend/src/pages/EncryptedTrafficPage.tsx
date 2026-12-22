import React from 'react';
import { Lock } from 'lucide-react';
import { Alert } from '../types';

interface EncryptedTrafficPageProps {
  alerts: Alert[];
}

export const EncryptedTrafficPage: React.FC<EncryptedTrafficPageProps> = ({ alerts }) => {
  const encAlerts = alerts.filter(a => a.threat_class === 'Encrypted Malware');

  const knownFingerprints = [
    { hash: 'a0e9f5d64349fb13191bc781f81f42e1', threat: 'Cobalt Strike HTTPS Beacon', risk: 'CRITICAL' },
    { hash: '6734f37431670b3ab4292b8f60f29984', threat: 'TrickBot / Emotet Dropper', risk: 'HIGH' },
    { hash: 'e7d705a3286e19ea42f587b344ee6865', threat: 'Metasploit Meterpreter Reverse TLS', risk: 'CRITICAL' },
    { hash: '51c64c77e60f3980eea90869b68c58a8', threat: 'Dridex Banking Trojan', risk: 'HIGH' },
    { hash: '3b5074b1b082e6e60ec96b881e3b0001', threat: 'AsyncRAT C2 Client', risk: 'HIGH' },
  ];

  return (
    <div className="p-6 space-y-6 max-w-7xl mx-auto">
      <div>
        <h2 className="text-lg font-bold text-white flex items-center gap-2">
          <Lock className="w-5 h-5 text-purple-400" />
          Encrypted Session Metadata Inspection
        </h2>
        <p className="text-xs text-slate-400">Detecting malware in TLS/QUIC without decrypting payloads</p>
      </div>

      <div className="p-4 bg-slate-900/90 border border-purple-500/30 rounded-xl flex items-start space-x-3">
        <Lock className="w-5 h-5 text-purple-400 shrink-0 mt-0.5" />
        <div>
          <span className="text-xs font-bold text-white block">Metadata-Only Analysis Policy</span>
          <p className="text-xs text-slate-300 mt-0.5 leading-relaxed">
            Encrypted traffic analyzed using metadata only. Payload decryption is disabled. JA3/JA4 fingerprinting,
            timing sequences, and record length statistics operate without breaking TLS/QUIC confidentiality.
          </p>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-3">
          <h3 className="text-sm font-bold text-white">Observable JA3 Malware Signatures</h3>
          <div className="space-y-2">
            {knownFingerprints.map((fp, idx) => (
              <div key={idx} className="p-2.5 bg-slate-900/60 border border-slate-800 rounded-lg flex items-center justify-between text-xs font-mono">
                <div>
                  <span className="text-cyan-300 font-semibold block">{fp.threat}</span>
                  <span className="text-slate-500 text-[11px] truncate max-w-[200px] block">{fp.hash}</span>
                </div>
                <span className={`px-2 py-0.5 rounded text-[10px] font-bold ${
                  fp.risk === 'CRITICAL' ? 'bg-rose-500/20 text-rose-300 border border-rose-500/40' : 'bg-amber-500/20 text-amber-300 border border-amber-500/40'
                }`}>
                  {fp.risk}
                </span>
              </div>
            ))}
          </div>
        </div>

        <div className="p-5 bg-[#0f172a] border border-slate-800 rounded-xl space-y-3">
          <h3 className="text-sm font-bold text-white">Active TLS/QUIC Incident Log</h3>
          <div className="space-y-2">
            {encAlerts.slice(0, 5).map((a) => (
              <div key={a.alert_id} className="p-2.5 bg-slate-900/60 border border-slate-800 rounded-lg space-y-1 text-xs font-mono">
                <div className="flex items-center justify-between">
                  <span className="text-rose-400 font-bold">{a.threat_subtype}</span>
                  <span className="text-slate-400 text-[10px]">{a.timestamp.slice(11, 19)}</span>
                </div>
                <div className="text-slate-300">Endpoint: {a.src_ip} → {a.dst_ip}</div>
                <div className="text-cyan-400 text-[11px]">Confidence: {(a.confidence * 100).toFixed(0)}%</div>
              </div>
            ))}
            {encAlerts.length === 0 && (
              <div className="text-center py-8 text-slate-500 font-mono text-xs">
                No active encrypted session anomalies flagged.
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};
