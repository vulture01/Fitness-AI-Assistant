import os
import time
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def generate_response(messages, model="openrouter/free"):

    if not API_KEY:
        raise ValueError("OpenRouter API key is missing.")

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.1,
        "max_tokens": 2048,
        "stream": False
    }

    start_time = time.perf_counter()

    response = requests.post(
        OPENROUTER_URL,
        headers=headers,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    data = response.json()

    duration = time.perf_counter() - start_time

    choice = data["choices"][0]
    answer = choice["message"]["content"]

    if not answer:
        raise ValueError("OpenRouter returned an empty answer.")

    return {
        "answer": answer,
        "duration": round(duration, 2),
        "tokens": data["usage"]["completion_tokens"],
        "done_reason": choice["finish_reason"],
        "model": data["model"]
    }