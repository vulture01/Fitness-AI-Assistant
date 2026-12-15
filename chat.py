import requests
from pathlib import Path
from providers.ollama_provider import generate_response

prompt_path = Path(__file__).with_name("prompt_config.txt")
system_prompt = prompt_path.read_text(encoding="utf-8")

messages = [
    {
        "role": "system",
        "content": system_prompt
    }
]

while True:

    prompt = input("\nYou: ").strip()

    if prompt.lower() == "exit":
        print("Program closed.")
        break

    if not prompt:
        continue

    messages.append({
        "role": "user",
        "content": prompt
    })

    try:
        result = generate_response(messages)

        answer = result["answer"]

        print("\nAI:", answer)
        print("\nResponse time:", result["duration"], "seconds")
        print("Generated tokens:", result["tokens"])
        print("Done reason:", result["done_reason"])

        messages.append({
            "role": "assistant",
            "content": answer
        })

    except requests.exceptions.ConnectionError:
        messages.pop()
        print("Error: Unable to connect to Ollama.")

    except requests.exceptions.Timeout:
        messages.pop()
        print("Error: Request timed out.")

    except requests.exceptions.RequestException as e:
        messages.pop()
        print("API Error:", e)

    except (KeyError, ValueError, TypeError):
        messages.pop()
        print("Error: Invalid response from Ollama.")