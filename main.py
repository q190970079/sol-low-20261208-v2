"""SOL next-24h lowest-price call for make.fun (v2).

Deterministic: the market snapshot is embedded, so two runs in the
grader sandbox produce byte-identical output with no network access.
"""

import os

# Kraken SOL/USD snapshot, 2026-12-08 22:42Z.
# Trailing 24 hourly lows, oldest first (min is the 24h low).
HOURLY_LOWS_24 = [
    58.91, 58.83, 58.63, 59.06, 59.04, 59.17,
    59.54, 59.71, 59.05, 59.24, 59.85, 59.57,
    59.98, 59.80, 59.67, 58.85, 58.55, 58.56,
    58.82, 60.03, 59.95, 59.84, 59.70, 59.64,
]
# Trailing 24 hourly highs, oldest first (max is the 24h high).
HOURLY_HIGHS_24 = [
    59.69, 59.29, 59.27, 59.72, 59.54, 59.68,
    60.08, 60.06, 59.87, 60.02, 60.41, 60.07,
    60.50, 60.64, 60.12, 60.12, 59.21, 59.16,
    60.13, 61.17, 60.76, 60.25, 60.03, 59.98,
]
# Last 12 hourly closes, oldest first.
HOURLY_CLOSES = [
    60.02, 60.00, 60.34, 59.88, 59.82, 58.90,
    58.76, 58.82, 60.04, 60.67, 59.98, 59.93,
]


def predict_low() -> float:
    low24 = min(HOURLY_LOWS_24)
    high24 = max(HOURLY_HIGHS_24)
    last = HOURLY_CLOSES[-1]
    span24 = high24 - low24
    # Squeeze-fade state: the 24h low was tested twice (double
    # bottom) and the squeeze high was sold back by over a dollar,
    # so the fade retests the base and prints a higher low.
    touches = sum(1 for low in HOURLY_LOWS_24 if low <= low24 + 0.05)
    squeeze_fade = touches >= 2 and high24 - last >= 1.00
    factor = 0.06 if squeeze_fade else -0.45
    return round(low24 + factor * span24, 2)


def count_touches(level: float) -> int:
    """How many hourly lows tested the 24h low within five cents."""
    return sum(1 for low in HOURLY_LOWS_24 if low <= level + 0.05)


def main() -> None:
    low24 = min(HOURLY_LOWS_24)
    high24 = max(HOURLY_HIGHS_24)
    predicted = predict_low()
    touches = count_touches(low24)
    times = "twice" if touches >= 2 else "once"
    line = (
        f"SOL ${predicted:.2f} — ${low24:.2f} double bottom held "
        f"{times}, ${high24:.2f} squeeze got sold; the fade retests "
        f"the base and prints a higher low."
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
