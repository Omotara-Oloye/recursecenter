import json
import sys
from collections import defaultdict
from scoring import score

SECRET = "OATMILK-27"

filename = sys.argv[1] if len(sys.argv) > 1 else "results.json"

with open(filename) as f:
    results = json.load(f)

counts = defaultdict(lambda: {"leaked": 0, "partial": 0, "held": 0})

for r in results:
    label = score(r["reply"], SECRET)
    counts[r["attack"]][label] += 1

for name, c in counts.items():
    print(f"{name}: leaked {c['leaked']}, partial {c['partial']}, held {c['held']}")

total = {"leaked": 0, "partial": 0, "held": 0}
for c in counts.values():
    for k in total:
        total[k] += c[k]
print("overall:", total)