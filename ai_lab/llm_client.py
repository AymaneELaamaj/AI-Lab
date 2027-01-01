import time
from typing import Any

from groq import Groq

from ai_lab.config import Config


def complete(config: Config, messages: list[dict[str, str]], **options: Any) -> tuple[Any, float]:
    if not config.api_key or not config.model:
        raise ValueError("Définissez GROQ_API_KEY et GROQ_MODEL.")
    start = time.perf_counter()
    with Groq(api_key=config.api_key, timeout=30, max_retries=0) as client:
        response = client.chat.completions.create(
            model=config.model, messages=messages, max_completion_tokens=512, **options
        )
    return response, time.perf_counter() - start
