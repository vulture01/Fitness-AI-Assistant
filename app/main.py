from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pathlib import Path
from typing import Literal
from app.providers.ollama_provider import generate_response as ollama_generate
from app.providers.openrouter_provider import generate_response as openrouter_generate
from app.providers.ollama_provider import get_models
import requests

app = FastAPI(title="Fitness AI Assistant", version="1.0.0")

frontend_path = Path(__file__).resolve().parent.parent / "frontend"

app.mount(
    "/static",
    StaticFiles(directory=frontend_path),
    name="static"
)

prompt_path = Path(__file__).resolve().parent.parent / "prompts" / "fitness_prompt.txt"
system_prompt = prompt_path.read_text(encoding="utf-8")


class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=8000)


class ChatRequest(BaseModel):
    provider: str = "ollama"
    prompt: str = Field(min_length=1, max_length=8000)
    history: list[Message] = Field(default_factory=list, max_length=20)


@app.get("/")
def home():
    return FileResponse(frontend_path / "index.html")


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/models")
def models():
    try:
        return get_models()

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=503,
            detail="Ollama is unavailable"
        )


@app.post("/chat")
def chat(request: ChatRequest):

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    messages.extend(
        message.model_dump() for message in request.history
    )

    messages.append({
        "role": "user",
        "content": request.prompt
    })

    try:
        if request.provider == "ollama":
            result = ollama_generate(messages)
        elif request.provider == "openrouter":
            result = openrouter_generate(messages)
        else:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported provider: {request.provider}"
            )   
        return result

    except requests.exceptions.Timeout:
        raise HTTPException(
            status_code=504,
            detail=f"{request.provider} request timed out"
        )

    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail=f"Unable to connect to {request.provider}"
        )

    except (requests.exceptions.RequestException, KeyError, ValueError, TypeError):
        raise HTTPException(
            status_code=502,
            detail=f"Invalid response from {request.provider}"
        )