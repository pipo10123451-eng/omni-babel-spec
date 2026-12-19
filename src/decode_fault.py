"""Minimal starter for mapping sample hardware fault tags to plain-English notes."""

SIGNATURES = {
    "RAIL_SAG_3V3": "3.3V rail dipped under load; check decoupling caps or supply current limit.",
    "PIN14_FLOAT": "Pin 14 looks floating/unterminated; verify jumper seating or pull resistor.",
    "I2C_NACK": "Target did not ACK on I2C bus; check address wiring and SDA/SCL pull-ups.",
}


def translate_fault(code: str) -> str:
    return SIGNATURES.get(code.upper(), f"Unknown signature '{code}'; capture longer waveform.")


if __name__ == "__main__":
    for sample in ("PIN14_FLOAT", "RAIL_SAG_3V3", "I2C_NACK"):
        print(f"{sample} -> {translate_fault(sample)}")
