import requests
import re
import asyncio
from app.core.config import OLLAMA_BASE_URL, MODEL, TEMPERATURE


async def ask_llm(prompt: str):
    """
    Call Ollama API to generate a response using LLaMA model.
    """
    url = f"{OLLAMA_BASE_URL}/api/generate"
    payload = {"model": MODEL, "prompt": prompt, "temperature": TEMPERATURE, "stream": False}

    # Run the request in a thread pool to avoid blocking
    response = await asyncio.to_thread(requests.post, url, json=payload)
    response.raise_for_status()

    result = response.json()
    text = result.get("response", "")

    # Extract JSON if wrapped in markdown code blocks
    json_match = re.search(r"```(?:json)?\s*([\s\S]*?)```", text)
    if json_match:
        text = json_match.group(1).strip()

    return text
