"""Consistency checks on Tables 2 and 3 of PMC11595934 (Meme et al., Materials 2024, 17, 5524).

1-3 need no random-number generator: they recompute the summaries the text reports from the
published tables. 4 tests whether Table 2 (temperatures) continues the seed-42 stream that
reproduces Table 3; the full screen of Table 2 against every indexed generator is saved under
screen/.

Run:  python checks.py      (needs numpy and scipy)
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent


def load(name):
    rows = list(csv.DictReader(open(HERE / name, encoding="utf-8")))
    cols = [c for c in rows[0] if c != "row"]
    return cols, np.array([[float(r[c]) for c in cols] for r in rows])


c3, t3 = load("table3_usage_time.csv")
c2, t2 = load("table2_temperatures.csv")

print("1. Table 3 (usage time, s): column summaries")
print("   text (4.2 Time of Use): 'an average of approximately 7.93 s, compared to 7.47 s for")
print("   pilot drill no. 1 and 7.754 s for pilot drill no. 3'")
for k, c in enumerate(c3):
    v = t3[:, k]
    print(f"   drill {k + 1}: mean {v.mean():.4f}  SD {v.std(ddof=1):.4f}  min {v.min():.2f}  "
          f"max {v.max():.2f}  n {len(v)}")
f = HERE / "table3_usage_time.csv"
raw = [r for r in csv.DictReader(open(f, encoding="utf-8"))]
short = [(r["row"], c, r[c]) for r in raw for c in c3 if len(r[c].split(".")[1]) < 2]
print(f"   cells printed with fewer than 2 decimals: {len(short)} "
      + ", ".join(f"row {r} drill {c3.index(c) + 1} '{v}'" for r, c, v in short))

print("\n2. Table 2 (temperatures, °C): which columns give the text's means")
print("   text (4.1 Temperature Variations): 'pilot drill no. 1 reached the highest average")
print("   temperature of 23.76 °C, compared to drills no. 2 and no. 3, which reached 23.07 °C and")
print("   23.10 °C'")
for k in range(3):
    mm, tip = t2[:, 2 * k], t2[:, 2 * k + 1]
    print(f"   drill {k + 1}: 15 mm {mm.mean():.4f} | tip {tip.mean():.4f} | "
          f"all 30 {np.r_[mm, tip].mean():.4f}")
d1 = t2[:, :2]
print(f"   drill 1, rows 1-6: 15 mm {d1[:6, 0].min()}-{d1[:6, 0].max()}, tip {d1[:6, 1].min()}-"
      f"{d1[:6, 1].max()}; rows 7-15: 15 mm {d1[6:, 0].min()}-{d1[6:, 0].max()}, tip "
      f"{d1[6:, 1].min()}-{d1[6:, 1].max()}")

print("\n3. Drill 2 vs drill 3 temperatures (text: 'no statistically significant differences')")
print("   The paper does not name its test; Welch t-tests on the published values:")
for lab, a, b in (("tip", t2[:, 3], t2[:, 5]), ("15 mm", t2[:, 2], t2[:, 4]),
                  ("all 30", np.r_[t2[:, 2], t2[:, 3]], np.r_[t2[:, 4], t2[:, 5]])):
    r = stats.ttest_ind(a, b, equal_var=False)
    print(f"   {lab:6s}: drill 2 {a.mean():.3f} vs drill 3 {b.mean():.3f}, t = {r.statistic:.3f}, "
          f"p = {r.pvalue:.3f}")
print("   Drill 1 vs drills 2 and 3 (the text reports drill 1 as hotter but gives no test):")
for k in (2, 3):
    r = stats.ttest_ind(t2[:, 1], t2[:, 2 * k - 1], equal_var=False)
    print(f"   tip, drill 1 vs drill {k}: t = {r.statistic:.3f}, p = {r.pvalue:.4f}")

print("\n4. Does Table 2 continue the seed-42 stream? (generator check)")
print("   For each Table 2 column and each start position 0-1999 of the seed-42 legacy normal")
print("   stream, is there any a, b with every cell = round(a + b*z, 1)? (exact LP feasibility)")
z = np.random.RandomState(42).standard_normal(2015)


def feasible(zz, p, half=0.05):
    n = len(p)
    A = np.r_[np.c_[np.ones(n), zz], -np.c_[np.ones(n), zz]]
    b = np.r_[p + half, -(p - half)]
    r = linprog([0, 0], A_ub=A, b_ub=b, bounds=[(None, None), (None, None)], method="highs")
    return r.status == 0


for k, c in enumerate(c2):
    p = t2[:, k]
    hits = [s for s in range(2000) if feasible(z[s:s + 15], p)]
    print(f"   {c}: {len(hits)} start positions fit" + (f" {hits[:10]}" if hits else ""))
print("   (screen/table2_screen/ holds the rngdetect screen of Table 2 against every indexed")
print("   generator and seed: 0 hits)")
