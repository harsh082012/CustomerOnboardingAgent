import requests
from prompts import ONBOARDING_PROMPT

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "mistral"  # local model

def generate_onboarding_plan(context: str, user_profile: dict) -> str:
    prompt = ONBOARDING_PROMPT.format(
        role=user_profile["role"],
        experience=user_profile["experience"],
        goal=user_profile["goal"],
        context=context
    )

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()

    return response.json()["response"]
