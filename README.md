# OmniBabel Spec

Experimental architecture, telemetry schemas, and starter tooling for a universal non-human translator:

1. **Hardware Fault Decoder (`specs/hardware-decoder.md`)** — Translating bus signals, pin states, and logs into plain-English diagnostics.
2. **Non-Human Signal Schemas (`specs/signal-schemas.md`)** — Structured envelopes for bio-acoustic, chemical/root-network, and hardware telemetry.
3. **Drop-Rewind Ring Buffer (`specs/rewind-buffer.md`)** — Real-time rolling capture spec for replaying dropped screws and transient faults.
4. **Starter CLI (`src/decode_fault.py`)** — Minimal Python prototype that maps sample bus/log anomalies to human-readable notes.

Status: Early spec & prototype.
