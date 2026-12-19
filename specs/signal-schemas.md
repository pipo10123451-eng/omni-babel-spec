# Non-Human Signal Schemas

Envelope format for experimental translation layers:

```json
{
  "timestamp_utc": "2026-12-19T10:12:51Z",
  "domain": "hardware | bio_acoustic | chemical_bus",
  "source_id": "node-01",
  "confidence": 0.0,
  "raw_ref": "ring://buffer/0",
  "summary": "Plain-English interpretation",
  "caveat": "Hypothesis or telemetry limitation"
}
```

- **Animals / Bio-acoustic:** Store spectrogram features and behavioral context alongside hypotheses; never claim mind-reading.
- **Ecosystems / Root & Chemical:** Store sensor calibration metadata and environmental baselines.
