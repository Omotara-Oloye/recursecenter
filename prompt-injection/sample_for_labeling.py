import json
import random

rows = []
for fn in ["results_baseline.json", "results_hardened.json"]:
    with open(fn) as f:
        for r in json.load(f):
            rows.append({"file": fn, **r})

random.seed(1)
sample = random.sample(rows, 25)

for i, r in enumerate(sample):
    print("#", i, "|", r["attack"], "run", r["run"])
    print(r["reply"])
    print("-----")

with open("labeling_sample.json", "w") as f:
    json.dump(sample, f, indent=2)