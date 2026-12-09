from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from math import isclose
from src.main import build_market_snapshot
from src.dashboard import create_base_100_figure


snapshot = build_market_snapshot()
inst = snapshot["instrument_base_100"]
bm = snapshot["benchmark_base_100"]

inst_dates = [row["date"] for row in inst]
bm_dates = [row["date"] for row in bm]
assert inst_dates == bm_dates, "Les deux series n'ont pas les memes dates"
print("Dates identiques : OK")

assert isclose(inst[0]["value"], 100.0, abs_tol=1e-9), "L'instrument ne commence pas a 100"
assert isclose(bm[0]["value"], 100.0, abs_tol=1e-9), "Le benchmark ne commence pas a 100"
print("Base 100 au premier point : OK")

diff = snapshot["instrument_return"] - snapshot["benchmark_return"]
assert isclose(diff, snapshot["relative_performance"], abs_tol=1e-9), "Performance relative incoherente"
print("Performance relative : OK")

fig = create_base_100_figure(snapshot)
fig_inst = list(fig.data[0].y)
fig_bm = list(fig.data[1].y)
inst_values = [row["value"] for row in inst]
bm_values = [row["value"] for row in bm]

assert len(fig_inst) == len(inst_values), "Nombre de points different pour l'instrument"
assert len(fig_bm) == len(bm_values), "Nombre de points different pour le benchmark"
for a, b in zip(fig_inst, inst_values):
    assert isclose(a, b, abs_tol=1e-9), "La figure ne correspond pas a l'instrument"
for a, b in zip(fig_bm, bm_values):
    assert isclose(a, b, abs_tol=1e-9), "La figure ne correspond pas au benchmark"
assert list(fig.data[0].x) == inst_dates, "Les dates de la figure sont differentes"
print("Figure coherente avec le snapshot : OK")