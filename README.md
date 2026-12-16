# Fitness AI Assistant

A domain-specific AI fitness assistant supporting both local LLM inference through Ollama and cloud-based inference through OpenRouter.

The application allows users to switch between AI providers while maintaining conversation context through a unified web interface.

## Objective

Build an end-to-end AI application demonstrating:

- Local and cloud-based LLM inference
- REST API integration
- API key authentication
- Prompt engineering
- Modular backend architecture
- Multi-provider routing
- Conversation context management
- API testing and error handling

## Features

- Local LLM inference using Ollama and Qwen3:8B
- Cloud LLM inference using OpenRouter
- Dynamic AI provider switching
- Fitness-specific system prompts
- Conversation history across providers
- Prompt-based domain restrictions
- Configurable generation parameters
- Response time and token metrics
- Generation completion status
- API error handling
- Environment-based API key configuration
- Terminal-based chatbot
- Web-based chat interface
- Interactive Swagger API documentation

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| Pydantic | Request validation |
| Requests | HTTP API communication |
| Ollama | Local LLM inference |
| Qwen3:8B | Local language model |
| OpenRouter | Cloud LLM inference |
| python-dotenv | Environment variable management |
| HTML | Frontend structure |
| CSS | Frontend styling |
| JavaScript | Frontend interaction and API communication |

## System Architecture

```text
                 User
                   |
            Web Interface
                   |
              FastAPI
                   |
            Provider Routing
              /          \
             /            \
     Ollama Provider    OpenRouter Provider
            |                   |
       Ollama API          OpenRouter API
            |                   |
        Qwen3:8B           Cloud LLM
            |                   |
             \                 /
              Unified Response
                     |
              Web Interface
```

The backend selects the appropriate AI provider based on the user's
request. Both providers return a common response structure, allowing
the frontend to communicate with either provider through a single
chat endpoint.

## Project Structure

```text
ollama-integration/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── providers/
│   ├── __init__.py
│   ├── ollama_provider.py
│   └── openrouter_provider.py
│
├── .env
├── .gitignore
├── chat.py
├── main.py
├── server.py
├── prompt_config.txt
├── requirements.txt
└── README.md
```

| File | Purpose |
|---|---|
| server.py | FastAPI backend and provider routing |
| ollama_provider.py | Local AI provider integration |
| openrouter_provider.py | Cloud AI provider integration |
| prompt_config.txt | Fitness-specific system instructions |
| chat.py | Terminal-based chatbot |
| main.py | Initial application entry point |
| index.html | Web interface structure |
| style.css | Web interface styling |
| script.js | Frontend API requests and conversation management |
| .env | Private environment variables |
| .gitignore | Excludes sensitive and unnecessary files |
| requirements.txt | Python dependencies |

## Installation

### 1. Prerequisites

- Python
- Ollama
- OpenRouter API key for cloud inference
- Internet connection for OpenRouter

### 2. Download the local model

```bash
ollama pull qwen3:8b
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure OpenRouter

Create a `.env` file in the project root.

```env
OPENROUTER_API_KEY=your_api_key_here
```

The OpenRouter API key is required only for cloud-based inference.

Never commit API keys or the `.env` file to GitHub.

## Running the Application

### Terminal Chatbot

Ensure Ollama is running.

```bash
python chat.py
```

### Web Application

Start the FastAPI server:

```bash
python -m uvicorn server:app --reload
```

Open the following address in your browser:

```text
http://127.0.0.1:8000
```

Select the preferred AI provider from the dropdown:

- Ollama — Local AI
- OpenRouter — Cloud AI

Enter a fitness-related question to begin the conversation.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Web interface |
| GET | /health | Backend health status |
| GET | /models | Available Ollama models |
| POST | /chat | Generate AI responses |
| GET | /docs | Interactive Swagger documentation |

## Example API Request

```json
{
    "provider": "ollama",
    "prompt": "What are the three heads of the triceps?",
    "history": []
}
```

To use cloud inference, change the provider to `openrouter`.

## Example API Response

```json
{
    "answer": "The three heads are the long, lateral and medial heads.",
    "duration": 13.65,
    "tokens": 93,
    "done_reason": "stop"
}
```

The OpenRouter provider also returns the model identifier.

## Error Handling

| Status Code | Description |
|---|---|
| 200 | Successful response |
| 400 | Unsupported AI provider |
| 422 | Invalid request data |
| 502 | Invalid provider response or upstream request failure |
| 503 | Provider connection failure |
| 504 | Provider request timeout |

## Manual Testing

The application was tested using Swagger UI and the web interface.

| Test | Result |
|---|---|
| Ollama API integration | Passed |
| OpenRouter API integration | Passed |
| Local inference through FastAPI | Passed |
| Cloud inference through FastAPI | Passed |
| Unsupported provider handling | Passed |
| Frontend chat integration | Passed |
| AI provider switching | Passed |
| Cross-provider conversation context | Passed |
| Response time and token metrics | Passed |

## Sample Performance Results

The same fitness-related question was tested using both providers
through Swagger UI.

| Metric | Ollama | OpenRouter |
|---|---|---|
| HTTP status | 200 | 200 |
| Response time | 18.98 seconds | 26.72 seconds |
| Reported tokens | 131 | 524 |
| Completion reason | stop | stop |

These results represent individual test requests rather than a
comprehensive performance benchmark. Token accounting, response length,
model selection, hardware and network conditions may differ between
providers.

## Security Considerations

- API keys are stored in environment variables.
- API requests to OpenRouter are handled by the backend.
- API keys are not required in frontend JavaScript.
- Request data is validated using Pydantic.
- Unsupported providers are rejected.
- Sensitive configuration files should be excluded from version control.

## Limitations

- Response quality depends on the underlying language model.
- Conversation history is temporary and shared across providers.
- Switching to OpenRouter sends included conversation history to
  an external AI service.
- OpenRouter requires an internet connection.
- Free cloud models may have rate limits or availability restrictions.
- Local inference performance depends on available hardware.
- Prompt-based domain restrictions are not guaranteed.
- Fitness information may contain inaccuracies.
- Automated testing and comprehensive benchmarking have not been
  implemented.
- Designed for local development rather than public production deployment.
- System prompt restrictions are susceptible to prompt injection.
- Strengthened system instructions reduce but do not eliminate
  prompt injection risks.

## Future Improvements

- Multiple model selection
- Retrieval-Augmented Generation (RAG)
- Persistent conversation history
- Streaming responses
- Automated model evaluation

## Author

Vignesh H

Developed as a practical AI engineering project to explore LLM
integration, REST APIs, prompt engineering and multi-provider
AI application development.