"""Regenerate Table 3 of PMC11595934 with NumPy's legacy random generator, seed 42.

Paper: Meme L., Bambini F., Pizzolante T., Principi M., Sampalmieri F., Mummolo S. "Microscopic
Analysis and Evaluation of Thermal Elevation and Wear of Drills for Implant Site Preparation: An
In Vitro Study." Materials 2024, 17(22), 5524. https://doi.org/10.3390/ma17225524

Table 3, "Measurements of usage time of the cutters to drill to the desired working length
(15 mm)", has three columns of 15 stopwatch times in seconds, printed with 2 decimals. All 45
cells equal three consecutive np.random.normal(mean, 0.5, 15) calls after np.random.seed(42).

Run:  python replay.py      (needs only numpy; exits non-zero if any cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated

# --- the generating recipe ---------------------------------------------------------------
np.random.seed(42)
drill1 = np.random.normal(7.47, 0.5, 15)    # stream positions 0-14
drill2 = np.random.normal(8.12, 0.5, 15)    # stream positions 15-29
drill3 = np.random.normal(7.89, 0.5, 15)    # stream positions 30-44
# each value then printed with 2 decimals

# the three calls continue one stream: positions 0-44 of RandomState(42).standard_normal(45)
z45 = np.random.RandomState(42).standard_normal(45)
assert np.array_equal(np.r_[drill1, drill2, drill3],
                      np.r_[7.47 + 0.5 * z45[:15], 8.12 + 0.5 * z45[15:30], 7.89 + 0.5 * z45[30:]])

COLS = ["Usage Time of Drill no. 1 in Sec", "Usage Time of Drill no. 2 in Sec",
        "Usage Time of Drill no. 3 in Sec"]
GEN = dict(zip(COLS, (drill1, drill2, drill3)))

# --- compare with the published table ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table3_usage_time.csv", encoding="utf-8")))
out, n_ok, n = [], 0, 0
per_col = {c: 0 for c in COLS}
for i, r in enumerate(rows):
    row = {"row": r["row"]}
    for c in COLS:
        p, g = float(r[c]), float(GEN[c][i])
        ok = float(f"{g:.2f}") == p          # the generated value printed with 2 decimals
        n_ok += ok
        per_col[c] += ok
        n += 1
        row[f"{c}_published"] = r[c]
        row[f"{c}_generated"] = repr(g)
        row[f"{c}_diff"] = sci(p - g)
    out.append(row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"{'row':>3} | " + " | ".join(f"drill {k} (pub / gen)" for k in (1, 2, 3)))
for r in out:
    print(f"{r['row']:>3} | " + " | ".join(
        f"{r[c + '_published']:>7} {float(r[c + '_generated']):7.2f}" for c in COLS))

# --- how tightly the cells pin down mean and SD --------------------------------------------
# For every SD on a fine grid, the means that keep all 15 cells within half a printed step
# (0.005) of a + b * z form an interval; report the overall ranges of feasible (mean, SD).
print("\nFeasible normal(mean, sd) for each column (all 15 cells printed as rounded):")
z_all = z45
for k, c in enumerate(COLS):
    z = z_all[15 * k:15 * k + 15]
    p = np.array([float(r[c]) for r in rows])
    feas = []
    for b in np.arange(0.495, 0.505, 1e-6):
        lo, hi = np.max(p - 0.005 - b * z), np.min(p + 0.005 - b * z)
        if lo <= hi:
            feas.append((b, lo, hi))
    bs = [f[0] for f in feas]
    a_lo, a_hi = min(f[1] for f in feas), max(f[2] for f in feas)
    print(f"  {c}: mean {a_lo:.4f}-{a_hi:.4f}, sd {min(bs):.4f}-{max(bs):.4f}")

print()
for c in COLS:
    print(f"{c}: {per_col[c]} of {len(rows)} cells reproduced")
print(f"\n{n_ok} of {n} published cells of Table 3 reproduced exactly at 2 decimals.")
sys.exit(0 if n_ok == n else 1)
