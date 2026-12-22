# UniThreat AI — Security & Threat Model

## Strict Read-Only Guarantees
1. **No Outbound Transmission**: The software contains zero networking routines that send packets to monitored subnets.
2. **No Decryption**: Payloads are never decrypted; session analysis is purely behavioral (JA3, record lengths, inter-arrival times).
3. **No External DNS Resolution**: Analysis enclave does not initiate recursive external lookups or WHOIS probing.
4. **Air-Gap Compliance**: Can run 100% offline without internet access.
