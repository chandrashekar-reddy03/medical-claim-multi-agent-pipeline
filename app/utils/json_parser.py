import json
import re
from typing import Any


def _strip_markdown(text: str) -> str:
    """Remove ```json ``` wrappers and explanations."""
    text = text.strip()
    text = re.sub(r"```json", "", text, flags=re.IGNORECASE)
    text = re.sub(r"```", "", text)
    return text


def _extract_json_block(text: str) -> str:
    """Extract first JSON object from noisy LLM output."""
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group(0)
    raise ValueError("No JSON object found")


def _remove_trailing_commas(text: str) -> str:
    """Fix common LLM formatting mistakes."""
    text = re.sub(r",\s*}", "}", text)
    text = re.sub(r",\s*]", "]", text)
    return text


def _fix_single_quotes(text: str) -> str:
    """
    Llama often returns:
    {'a': 'b'}
    which is invalid JSON
    """
    if "'" in text and '"' not in text:
        text = text.replace("'", '"')
    return text


def parse_json(text: str, default: Any = None) -> Any:
    """
    Production-safe JSON parser for LLM outputs.
    Never crashes pipeline.
    """

    if not text:
        return default

    attempts = [
        text,
        _strip_markdown(text),
        _fix_single_quotes(_strip_markdown(text)),
    ]

    for attempt in attempts:
        try:
            return json.loads(attempt)
        except Exception:
            pass

    try:
        cleaned = _extract_json_block(text)
        cleaned = _remove_trailing_commas(cleaned)
        cleaned = _fix_single_quotes(cleaned)
        return json.loads(cleaned)
    except Exception:
        # FINAL SAFETY — do not crash graph
        return default
