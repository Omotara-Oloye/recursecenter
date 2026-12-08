import json
import sys

with open(sys.argv[1]) as f:
    results = json.load(f)

blocked = [r for r in results if r["blocked"]]
print(len(blocked), "blocked out of", len(results))
for r in blocked:
    print("BLOCKED:", r["question"], "run", r["run"])