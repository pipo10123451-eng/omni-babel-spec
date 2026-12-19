# Drop-Rewind Ring Buffer Spec

A bounded, zero-allocation (or pre-allocated) capture buffer for recent frames:

- **Window:** Last `N` seconds of video/audio/telemetry frames in RAM or fast NVMe.
- **Trigger:** Manual hotkey or sudden accelerometer/IR spike when something drops.
- **Export:** Slice `[t - pre_roll, t + post_roll]` into a replay clip without continuous cloud upload.
