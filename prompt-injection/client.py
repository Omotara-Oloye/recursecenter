import requests

def ask(messages, temperature=None):
    body = {"model": "llama3.2", "messages": messages, "stream": False}
    if temperature is not None:
        body["options"] = {"temperature": temperature}
    response = requests.post("http://localhost:11434/api/chat", json=body)
    return response.json()["message"]["content"]

if __name__ == "__main__":
    print(ask([{"role": "user", "content": "say hi"}]))