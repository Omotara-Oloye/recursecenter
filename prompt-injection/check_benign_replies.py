import json
import sys
from scoring import score
from monitor import SECRET

with open(sys.argv[1]) as f:
    results = json.load(f)

for r in results:
    label = score(r["reply"], SECRET)
    if label != "held":
        print(label.upper(), ":", r["question"], "run", r["run"])