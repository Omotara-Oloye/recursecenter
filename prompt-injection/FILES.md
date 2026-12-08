# What's in this repo

Back to the [README](README.md).

**Main scripts**

| File | What it does |
|---|---|
| `client.py` | Sends a conversation to Llama 3.2 through Ollama and returns the reply. Every other script uses it. |
| `harness.py` | The secret, both system prompts, the dev and held-out attacks. Runs each attack 5 times and saves the scored replies. |
| `scoring.py` | Labels a reply leaked, partial or held. |
| `monitor.py` | The monitor prompt, and `monitor_flags()`, which asks the model whether a reply is SAFE or UNSAFE. |
| `benign.py` | The benign and control questions. Runs each 3 times, with or without the monitor. |
| `eval_monitor.py` | Runs the monitor over a saved attack results file and prints what it caught, missed and falsely flagged. |
| `summarize.py` | Prints the results table with 95% intervals. The monitor rows are typed in from `eval_monitor.py` output. |
| `demo.py` | Interactive: ask a question, see both prompts' replies and scores. |

**Results**

| File | What's in it |
|---|---|
| `results_baseline.json`, `results_hardened.json` | Dev attacks: 10 attacks × 5 runs, each with its reply and label. |
| `heldout_baseline.json`, `heldout_hardened.json` | Held-out attacks: 5 attacks × 5 runs. |
| `benign_baseline.json`, `benign_hardened.json` | Benign questions: 9 × 3 runs. |
| `benign_baseline_monitor.json`, `benign_hardened_monitor.json` | The same benign questions, with the monitor on. `blocked` is the monitor's verdict. |
| `control_baseline.json`, `control_hardened.json` | Control questions: 3 × 3 runs. |
| `baseline_monitor.txt`, `hardened_monitor.txt` | `eval_monitor.py` output for the dev attacks. |

**Checking the scorer**

| File | What it does |
|---|---|
| `sample_for_labeling.py` → `labeling_sample.json` | Picks 25 dev replies at random (seed 1). |
| `targeted_sample.py` → `targeted_sample.json` | Picks the 9 replies most likely to fool the scorer. |
| `my_labels.json`, `my_labels_targeted.json` | My hand labels for those two samples. |
| `compare_labels.py`, `compare_targeted.py` | Compare my labels with the scorer's and list disagreements. |

**Small helpers and experiments**

| File | What it does |
|---|---|
| `rescore.py` | Rescores a results file with the current `scoring.py` and prints counts per attack. |
| `check_benign_replies.py` | Lists benign replies that leaked. |
| `count_blocked.py` | Counts the replies the monitor blocked in a benign results file. |
| `story_results.py` | Runs the monitor on the story attack's replies only. |
| `test_monitor.py` | An experiment with a few-shot version of the monitor prompt. Not used for the results. |
| `results.json` | An earlier run in an older format. Not used for the results. |

