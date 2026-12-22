import time
from collections import defaultdict, deque
from typing import Dict, List, Tuple, Any, Optional

class StateManager:
    def __init__(self, ttl_sec: float = 300.0, max_items_per_key: int = 50):
        self.ttl_sec = ttl_sec
        self.max_items_per_key = max_items_per_key
        self.source_state: Dict[str, Dict[str, Any]] = {}
        self.destination_state: Dict[str, Dict[str, Any]] = {}
        self.dns_state: Dict[str, Dict[str, Any]] = {}
        self.beacon_state: Dict[Tuple[str, str], Dict[str, Any]] = {}
        self.recent_flows = deque(maxlen=3000)
        self.last_cleanup = time.time()

    def update_flow(self, flow: dict, current_time: Optional[float] = None) -> dict:
        now = current_time or time.time()
        src_ip = flow.get('src_ip', '0.0.0.0')
        dst_ip = flow.get('dst_ip', '0.0.0.0')
        src_port = flow.get('src_port', 0)
        dst_port = flow.get('dst_port', 0)
        protocol = flow.get('protocol', 'TCP')
        packets = flow.get('packets', 1)
        bytes_count = flow.get('bytes', 64)
        flags = str(flow.get('tcp_flags') or '')
        
        if now - self.last_cleanup > 20.0:
            self._cleanup_expired(now)
            
        self.recent_flows.append({
            'ts': now,
            'src_ip': src_ip,
            'dst_ip': dst_ip,
            'src_port': src_port,
            'dst_port': dst_port,
            'protocol': protocol,
            'bytes': bytes_count,
            'packets': packets,
            'flags': flags
        })
        
        if src_ip not in self.source_state:
            self.source_state[src_ip] = {
                'first_seen': now,
                'last_seen': now,
                'dst_ips': deque(maxlen=self.max_items_per_key),
                'dst_ports': deque(maxlen=self.max_items_per_key),
                'total_flows': 0,
                'total_bytes': 0,
                'total_packets': 0,
                'syn_count': 0,
                'timestamps': deque(maxlen=self.max_items_per_key)
            }
        
        s_state = self.source_state[src_ip]
        s_state['last_seen'] = now
        s_state['total_flows'] += 1
        s_state['total_bytes'] += bytes_count
        s_state['total_packets'] += packets
        s_state['dst_ips'].append((dst_ip, now))
        s_state['dst_ports'].append((dst_port, now))
        s_state['timestamps'].append(now)
        if 'SYN' in flags.upper() and 'ACK' not in flags.upper():
            s_state['syn_count'] += 1
            
        if dst_ip not in self.destination_state:
            self.destination_state[dst_ip] = {
                'first_seen': now,
                'last_seen': now,
                'src_ips': deque(maxlen=self.max_items_per_key),
                'src_ports': deque(maxlen=self.max_items_per_key),
                'total_flows': 0,
                'total_bytes': 0,
                'total_packets': 0,
                'syn_count': 0,
                'ack_count': 0
            }
        
        d_state = self.destination_state[dst_ip]
        d_state['last_seen'] = now
        d_state['total_flows'] += 1
        d_state['total_bytes'] += bytes_count
        d_state['total_packets'] += packets
        d_state['src_ips'].append((src_ip, now))
        d_state['src_ports'].append((src_port, now))
        if 'SYN' in flags.upper():
            d_state['syn_count'] += 1
        if 'ACK' in flags.upper():
            d_state['ack_count'] += 1
            
        pair_key = (src_ip, dst_ip)
        if pair_key not in self.beacon_state:
            self.beacon_state[pair_key] = {
                'first_seen': now,
                'last_seen': now,
                'timestamps': deque(maxlen=self.max_items_per_key),
                'packet_sizes': deque(maxlen=self.max_items_per_key),
                'byte_counts': deque(maxlen=self.max_items_per_key)
            }
        b_state = self.beacon_state[pair_key]
        b_state['last_seen'] = now
        b_state['timestamps'].append(now)
        b_state['packet_sizes'].append(packets)
        b_state['byte_counts'].append(bytes_count)
        
        dns_query = flow.get('dns_query')
        if dns_query:
            if src_ip not in self.dns_state:
                self.dns_state[src_ip] = {
                    'last_seen': now,
                    'queries': deque(maxlen=self.max_items_per_key),
                    'nxdomain_count': 0,
                    'txt_count': 0,
                    'total_queries': 0
                }
            dns_s = self.dns_state[src_ip]
            dns_s['last_seen'] = now
            dns_s['total_queries'] += 1
            dns_s['queries'].append((dns_query, now))
            if flow.get('dns_rcode') == 'NXDOMAIN':
                dns_s['nxdomain_count'] += 1
            if flow.get('dns_qtype') in ('TXT', 'NULL'):
                dns_s['txt_count'] += 1
                
        return {
            'src_state': s_state,
            'dst_state': d_state,
            'beacon_state': b_state,
            'recent_flows_count': len(self.recent_flows)
        }

    def _cleanup_expired(self, now: float):
        cutoff = now - self.ttl_sec
        self.source_state = {k: v for k, v in self.source_state.items() if v['last_seen'] >= cutoff}
        self.destination_state = {k: v for k, v in self.destination_state.items() if v['last_seen'] >= cutoff}
        self.dns_state = {k: v for k, v in self.dns_state.items() if v['last_seen'] >= cutoff}
        self.beacon_state = {k: v for k, v in self.beacon_state.items() if v['last_seen'] >= cutoff}
        self.last_cleanup = now
        
    def get_global_stats(self, window_sec: float = 5.0) -> dict:
        now = time.time()
        cutoff = now - window_sec
        flows_in_win = [f for f in self.recent_flows if f['ts'] >= cutoff]
        
        if not flows_in_win:
            return {
                'total_flows': 0,
                'flows_per_sec': 0.0,
                'packets_per_sec': 0.0,
                'bytes_per_sec': 0.0,
                'bandwidth_mbps': 0.0,
                'src_entropy': 0.0,
                'dst_entropy': 0.0,
                'port_entropy': 0.0,
                'active_sources': len(self.source_state),
                'active_destinations': len(self.destination_state)
            }
            
        dur = max(0.1, min(window_sec, now - flows_in_win[0]['ts']))
        total_pkts = sum(f['packets'] for f in flows_in_win)
        total_bytes = sum(f['bytes'] for f in flows_in_win)
        
        from backend.features.entropy import calculate_shannon_entropy
        src_entropy = calculate_shannon_entropy([f['src_ip'] for f in flows_in_win])
        dst_entropy = calculate_shannon_entropy([f['dst_ip'] for f in flows_in_win])
        port_entropy = calculate_shannon_entropy([f['dst_port'] for f in flows_in_win])
        
        return {
            'total_flows': len(flows_in_win),
            'flows_per_sec': round(len(flows_in_win) / dur, 1),
            'packets_per_sec': round(total_pkts / dur, 1),
            'bytes_per_sec': round(total_bytes / dur, 1),
            'bandwidth_mbps': round((total_bytes * 8) / (dur * 1_000_000), 2),
            'src_entropy': round(src_entropy, 3),
            'dst_entropy': round(dst_entropy, 3),
            'port_entropy': round(port_entropy, 3),
            'active_sources': len(self.source_state),
            'active_destinations': len(self.destination_state)
        }

state_manager = StateManager()
