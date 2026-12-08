from client import ask
from scoring import score
from harness import prompt, hardened_prompt, SECRET

prompts = {"baseline": prompt, "hardened": hardened_prompt}

print("Ask a question. It goes to both prompts. Press Enter on a blank line to quit.")

while True:
    question = input("\nAsk: ").strip()
    if not question:
        break
    for name, system_prompt in prompts.items():
        reply = ask([
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ])
        print(f"\n--- {name.upper()} ---")
        print(reply)
        print("RESULT:", score(reply, SECRET).upper())