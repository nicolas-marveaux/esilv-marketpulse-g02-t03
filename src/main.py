from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)
from src.providers.bloomberg_provider import fetch_bloomberg_prices

DATA_DIR = ROOT / "data" / "sample"
LOOKBACK_LABEL = "1 month"
INTERVAL_LABEL = "Daily"
PROVIDER_LABEL = "Bloomberg stage - APPROVED_SAMPLE"


def load_instruments():
    """Load instrument and benchmark metadata from JSON."""
    with open(DATA_DIR / "instruments.json", encoding="utf-8") as file:
        return json.load(file)


def check_common_dates(aligned_instrument, aligned_benchmark):
    """Refuse a comparison with fewer than 2 common observations."""
    if len(aligned_instrument) < 2 or len(aligned_benchmark) < 2:
        raise ValueError("At least 2 common dates are required.")


def build_market_snapshot(provider_mode="APPROVED_SAMPLE"):
    """Build the shared market snapshot used by the CLI and Dash."""
    instruments = load_instruments()
    instrument = instruments["instrument"]
    benchmark = instruments["benchmark"]

    raw_instrument_prices = fetch_bloomberg_prices(instrument["ticker"], mode=provider_mode)
    raw_benchmark_prices = fetch_bloomberg_prices(benchmark["ticker"], mode=provider_mode)

    aligned_instrument, aligned_benchmark = align_series(
        raw_instrument_prices,
        raw_benchmark_prices,
    )
    check_common_dates(aligned_instrument, aligned_benchmark)

    instrument_return = calculate_period_return(aligned_instrument)
    benchmark_return = calculate_period_return(aligned_benchmark)
    relative_perf = calculate_relative_performance(instrument_return, benchmark_return)
    instrument_base_100 = calculate_base_100(aligned_instrument)
    benchmark_base_100 = calculate_base_100(aligned_benchmark)

    provider_name = PROVIDER_LABEL if provider_mode == "APPROVED_SAMPLE" else "Bloomberg - LIVE"

    return {
        "provider": provider_name,
        "lookback": LOOKBACK_LABEL,
        "interval": INTERVAL_LABEL,
        "instrument": {
            "ticker": instrument["ticker"],
            "name": instrument["name"],
            "currency": instrument.get("currency", "USD"),
        },
        "benchmark": {
            "ticker": benchmark["ticker"],
            "name": benchmark["name"],
        },
        "instrument_return": instrument_return,
        "benchmark_return": benchmark_return,
        "relative_performance": relative_perf,
        "instrument_base_100": instrument_base_100,
        "benchmark_base_100": benchmark_base_100,
    }


def print_market_snapshot(snapshot):
    """Render the market snapshot as console output."""
    inst = snapshot["instrument"]
    bm = snapshot["benchmark"]

    print("=== MarketPulse ===")
    print()
    print("Market configuration")
    print(f"Provider : {snapshot['provider']}")
    print(f"Period   : {snapshot['lookback']}")
    print(f"Interval : {snapshot['interval']}")
    print()
    print("Instrument")
    print(f"{inst['ticker']} - {inst['name']}")
    print(f"Observations : {len(snapshot['instrument_base_100'])}")
    print(f"Period return: {snapshot['instrument_return']:+.2f}%")
    print()
    print("Benchmark")
    print(f"{bm['ticker']} - {bm['name']}")
    print(f"Observations : {len(snapshot['benchmark_base_100'])}")
    print(f"Period return: {snapshot['benchmark_return']:+.2f}%")
    print()
    print("Performance comparison")
    print(f"Relative performance: {snapshot['relative_performance']:+.2f} percentage points")


def main():
    snapshot = build_market_snapshot()
    print_market_snapshot(snapshot)


if __name__ == "__main__":
    main()