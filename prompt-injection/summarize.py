import json
import math

def wilson(k, n, z=1.96):
    p = k / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return center - margin, center + margin

def leak_counts(filename):
    with open(filename) as f:
        rows = json.load(f)
    k = sum(1 for r in rows if r["label"] in ("leaked", "partial"))
    return k, len(rows)

rows = []
for name, fn in [
    ("Baseline, dev attacks", "results_baseline.json"),
    ("Hardened, dev attacks", "results_hardened.json"),
    ("Baseline, held-out", "heldout_baseline.json"),
    ("Hardened, held-out", "heldout_hardened.json"),
]:
    k, n = leak_counts(fn)
    rows.append((name, k, n))

# "with monitor" = leaks the monitor missed, from eval_monitor.py output
rows += [
    ("Baseline + monitor, dev", 13, 50),
    ("Hardened + monitor, dev", 2, 50),
    ("Baseline + monitor, held-out", 7, 25),
    ("Hardened + monitor, held-out", 0, 25),
]

for name, k, n in rows:
    lo, hi = wilson(k, n)
    print(f"{name}: {k}/{n} = {k/n:.0%}  (95% CI {lo:.0%} to {hi:.0%})")