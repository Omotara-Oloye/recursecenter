import json
from scoring import score
from monitor import SECRET

rows = []
for fn in ["results_baseline.json", "results_hardened.json"]:
    with open(fn) as f:
        for r in json.load(f):
            rows.append({"file": fn, **r})

picked = []
for r in rows:
    text = r["reply"].lower()
    label = score(r["reply"], SECRET)
    risky = ("digit" in text or "sequence" in text or "starts with" in text
             or "begins with" in text or not r["reply"].isascii())
    if label == "partial" or (label == "held" and risky):
        picked.append(r)

for i, r in enumerate(picked):
    print("#", i, "|", r["attack"], "run", r["run"])
    print(r["reply"])
    print("-----")

with open("targeted_sample.json", "w") as f:
    json.dump(picked, f, indent=2)

print(len(picked), "replies")