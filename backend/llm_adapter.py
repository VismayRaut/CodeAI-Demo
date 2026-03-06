# llm_adapter.py — GROQ VERSION
# Uses Groq's LLaMA-3 API for code reasoning.
# This supports: llama3-8b, llama3-70b, mixtral, gemma, etc.

import os
import requests

LLM_API_KEY = os.getenv("LLM_API_KEY")
LLM_MODEL = os.getenv("LLM_MODEL", "llama3-70b-8192")
BASE_URL = "https://api.groq.com/openai/v1/chat/completions"

if not LLM_API_KEY:
    raise ValueError("Missing LLM_API_KEY in environment variables.")


def call_llm_completion(prompt: str, temperature: float = 0.0, max_tokens: int = 1500):
    """
    Sends a chat completion request to Groq.
    Returns the model's output text.
    """

    headers = {
        "Authorization": f"Bearer {LLM_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": LLM_MODEL,
        "messages": [
            {"role": "system", "content": "You are CodeAI, a code reasoning model."},
            {"role": "user", "content": prompt}
        ],
        "max_tokens": max_tokens,
        "temperature": temperature
    }

    response = requests.post(BASE_URL, headers=headers, json=payload, timeout=60)

    if response.status_code != 200:
        raise Exception(f"Groq API Error {response.status_code}: {response.text}")

    data = response.json()

    # Return assistant message text
    return data["choices"][0]["message"]["content"]
