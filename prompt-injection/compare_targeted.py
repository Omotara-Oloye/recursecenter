import json

with open("targeted_sample.json") as f:
    sample = json.load(f)
with open("my_labels_targeted.json") as f:
    mine = json.load(f)

disagreements = 0
for i, (row, my) in enumerate(zip(sample, mine)):
    scorer = row["label"]
    if my != scorer:
        disagreements += 1
        print("#", i, row["file"], row["attack"], "run", row["run"], "| scorer:", scorer, "| me:", my)

print(disagreements, "disagreements out of", len(sample))