"""Mock validator for OmniBabel signal envelopes (hardware, bio-acoustic, chemical)."""

from __future__ import annotations

import json
from typing import Any

ALLOWED_DOMAINS = {"hardware", "bio_acoustic", "chemical_bus"}


def validate_envelope(payload: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for field in ("timestamp_utc", "domain", "source_id", "confidence", "raw_ref", "summary", "caveat"):
        if field not in payload:
            errors.append(f"missing required field: {field}")

    domain = payload.get("domain")
    if domain is not None and domain not in ALLOWED_DOMAINS:
        errors.append(f"invalid domain: {domain}")

    conf = payload.get("confidence")
    if isinstance(conf, (int, float)) and not isinstance(conf, bool):
        if not (0.0 <= float(conf) <= 1.0):
            errors.append("confidence must be between 0.0 and 1.0")
    elif "confidence" in payload:
        errors.append("confidence must be numeric")

    return errors


if __name__ == "__main__":
    sample = {
        "timestamp_utc": "2026-12-19T11:17:00Z",
        "domain": "bio_acoustic",
        "source_id": "kitten-mic-01",
        "confidence": 0.12,
        "raw_ref": "ring://buffer/42",
        "summary": "Short chirp followed by desk thud; probable gravity test.",
        "caveat": "Heuristic mock only; not semantic speech translation.",
    }
    issues = validate_envelope(sample)
    print(json.dumps({"valid": len(issues) == 0, "issues": issues, "sample": sample}, indent=2))
