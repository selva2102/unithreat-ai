# UniThreat AI — System Limitations

1. **Unidirectional Blindness**: Because return traffic (SYN-ACK or server responses) may not traverse the unidirectional TAP, the system cannot verify if an attack succeeded on the target host—only that the attack pattern was initiated.
2. **Encrypted Content Opacity**: Without decryption, high-entropy benign content cannot be distinguished from high-entropy encrypted payloads except via metadata and timing.
3. **Hardware Clock Drift**: Accurate beaconing analysis relies on timestamp fidelity from the TAP capture NIC.
