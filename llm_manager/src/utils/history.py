import json
import os
import threading

lock = threading.Lock()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # utils/
DATA_DIR = os.path.join(BASE_DIR, "../data")
os.makedirs(DATA_DIR, exist_ok=True)
HISTORY_FILE = os.path.join(DATA_DIR, "history.json")


def save_history(model_name: str, prompt: str, response: str, tokens: int):
    entry = {
        "model": model_name,
        "prompt": prompt,
        "response": response,
        "tokens": tokens
    }

    with lock:
        if not os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "w") as f:
                json.dump([], f)

        try:
            with open(HISTORY_FILE, "r") as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    data = []
        except FileNotFoundError:
            data = []

        data.append(entry)

        with open(HISTORY_FILE, "w") as f:
            json.dump(data, f, indent=2)