"""A fixed-snapshot SOL downside call; all arithmetic is offline and decimal."""

from decimal import Decimal, ROUND_HALF_UP, localcontext
import os
from pathlib import Path
import sys


SNAPSHOT_AT_UTC = "2026-12-08T15:02:04Z"
LOW_24H = Decimal("58.68")
HIGH_24H = Decimal("62.23")
WEEKLY_CHANGE_PERCENT = Decimal("-19.2419")

# Binance SOLUSDT: date, open, high, low, close. Only closed UTC days.
# The first close supplies the previous close for the following 14 true ranges.
DAILY_CANDLES = (
    ("2026-11-23", "70.74", "78.48", "69.89", "72.03"),
    ("2026-11-24", "72.02", "72.69", "68.57", "69.69"),
    ("2026-11-25", "69.69", "71.07", "65.84", "70.47"),
    ("2026-11-26", "70.47", "71.95", "69.71", "71.03"),
    ("2026-11-27", "71.03", "73.93", "70.12", "71.66"),
    ("2026-11-28", "71.65", "72.28", "70.07", "70.53"),
    ("2026-11-29", "70.53", "72.89", "69.12", "71.39"),
    ("2026-11-30", "71.39", "72.86", "70.16", "72.57"),
    ("2026-12-01", "72.57", "74.25", "71.96", "72.49"),
    ("2026-12-02", "72.48", "73.75", "70.38", "70.55"),
    ("2026-12-03", "70.56", "71.53", "62.35", "68.76"),
    ("2026-12-04", "68.77", "69.90", "52.00", "57.61"),
    ("2026-12-05", "57.61", "58.14", "53.02", "56.63"),
    ("2026-12-06", "56.62", "63.00", "56.49", "61.20"),
    ("2026-12-07", "61.20", "62.97", "58.94", "59.15"),
)


def average_true_range(candles):
    """Simple ATR14, including gaps to the previous day's close."""
    if len(candles) < 15:
        raise ValueError("ATR14 needs fifteen completed daily candles.")
    true_ranges = []
    for previous, current in zip(candles[-15:-1], candles[-14:]):
        high, low = Decimal(current[2]), Decimal(current[3])
        previous_close = Decimal(previous[4])
        true_ranges.append(max(high - low, abs(high - previous_close), abs(low - previous_close)))
    return sum(true_ranges, Decimal(0)) / Decimal(14)


def predict_low(candles=DAILY_CANDLES, low_24h=LOW_24H, high_24h=HIGH_24H):
    """Choose the deeper of a range extension and a half-ATR support break."""
    if not Decimal(0) < low_24h < high_24h or WEEKLY_CHANGE_PERCENT >= 0:
        raise ValueError("This breakdown model needs a positive range and a falling week.")
    with localcontext() as context:
        context.prec = 28
        atr = average_true_range(candles)
        rebound = next(day for day in reversed(candles) if Decimal(day[4]) > Decimal(day[1]))
        rebound_base = Decimal(rebound[3])
        range_extension = low_24h - (high_24h - low_24h)
        support_extension = rebound_base - atr / Decimal(2)
        return min(range_extension, support_extension).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def render_call():
    weekly_slide = abs(WEEKLY_CHANGE_PERCENT).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    reason = f"{weekly_slide}% weekly slide breaks Sunday's floor toward Friday's crash wick."
    text = f"${predict_low():.2f} — {reason}\n"
    if not 1 <= len(text) <= 180 or text.count("\n") != 1 or predict_low() <= 0:
        raise ValueError("The call must fit the gate as one positive-price line.")
    return text


def emit_call():
    """Use the grader's output directory, or stdout alone on a local run."""
    payload = render_call().encode("utf-8")
    configured_directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    output_directory = None
    if configured_directory is not None:
        if not configured_directory:
            raise ValueError("MAKEFUN_OUTPUT_DIR must name an existing directory.")
        output_directory = Path(configured_directory)
    elif Path("/output").is_dir():
        output_directory = Path("/output")

    if output_directory is not None:
        if not output_directory.is_dir():
            raise ValueError("MAKEFUN_OUTPUT_DIR must name an existing directory.")
        artifact = output_directory / "entry.txt"
        artifact.write_bytes(payload)
        # The grader reads as a different user; even umask 077 must leave it readable.
        artifact.chmod(0o644)
    sys.stdout.buffer.write(payload)


if __name__ == "__main__":
    try:
        emit_call()
    except (OSError, ValueError) as error:
        sys.stderr.write(f"Cannot produce the SOL call: {error}\n")
        raise SystemExit(1)
