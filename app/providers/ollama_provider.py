import requests

OLLAMA_URL = "http://localhost:11434"


def get_models():
    response = requests.get(
        f"{OLLAMA_URL}/api/tags",
        timeout=10
    )

    response.raise_for_status()
    data = response.json()

    return data["models"]


def generate_response(messages, model="qwen3:8b"):

    payload = {
        "model": model,
        "messages": messages,
        "options": {
            "temperature": 0.1,
            "top_p": 0.9,
            "top_k": 40,
            "num_predict": 512
        },
        "think": False,
        "stream": False
    }

    response = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json=payload,
        timeout=120
    )

    response.raise_for_status()
    data = response.json()

    return {
        "answer": data["message"]["content"],
        "duration": round(data["total_duration"] / 1000000000, 2),
        "tokens": data["eval_count"],
        "done_reason": data["done_reason"]
    }