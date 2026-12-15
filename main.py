from providers.ollama_provider import get_models

models = get_models()

for model in models:
    print(
        model["name"],
        model["details"]["parameter_size"],
        sep=" - "
    )