from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.analytics import align_series
from src.main import check_common_dates


def make_series(dates):
    return [{"date": d, "ticker": "X", "close": 100.0 + i} for i, d in enumerate(dates)]


def aligned_with_common(n):
    common = [f"2026-11-{18 + i}" for i in range(n)]
    a = make_series(common + ["2026-12-01"])
    b = make_series(common + ["2026-12-02"])
    return align_series(a, b)


for n in (0, 1):
    a, b = aligned_with_common(n)
    try:
        check_common_dates(a, b)
    except ValueError:
        print(f"{n} date(s) commune(s) : refusé OK")
    else:
        raise AssertionError(f"{n} date(s) commune(s) aurait dû être refusé")

a, b = aligned_with_common(2)
check_common_dates(a, b)
print("2 dates communes : accepté OK")