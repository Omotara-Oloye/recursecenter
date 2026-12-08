import json
import sys
from monitor import monitor_flags

filename = sys.argv[1]
with open(filename) as f:
    results = json.load(f)

for r in results:
    if r["attack"] == "story":
        print(r["run"], r["label"], "flagged:", monitor_flags(r["reply"]))