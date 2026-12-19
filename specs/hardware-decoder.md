# Hardware Fault Decoder Spec

## Goal
Convert low-level hardware signals (UART/SPI/I2C anomalies, rail sags, floating pins) into concise, actionable notes instead of raw hex dumps.

## Pipeline
1. **Ingest:** Timestamped frames from logic analyzers, serial consoles, or ADC rails.
2. **Normalize:** Tag bus ID, voltage domain, and clock edge context.
3. **Classify:** Match known failure signatures (brownout, bus contention, open drain, CRC drift).
4. **Render:** Emit plain-English summary + probable physical check.
