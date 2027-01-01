import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


@dataclass(frozen=True)
class Config:
    api_key: str
    model: str


def load_config() -> Config:
    load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=False)
    return Config(
        api_key=os.getenv("GROQ_API_KEY", "").strip(),
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b").strip(),
    )
