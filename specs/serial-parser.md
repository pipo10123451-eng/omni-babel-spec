# Serial & Logic-Analyzer Parser Spec

## Supported Input Shapes
- Line-oriented UART/console logs (`[timestamp] BUS_ID EVENT key=val`)
- Logic-analyzer CSV exports (`Time [s], Channel, Value`)

## Normalization Rules
1. Strip ANSI escape sequences and trailing CR/LF.
2. Map channel names to canonical bus IDs (`UART0`, `I2C0`, `SPI0`, `RAIL_3V3`).
3. Emit a JSONL stream compatible with `specs/signal-schemas.md`.
