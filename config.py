from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


BASE_DIR = Path(__file__).parent


@dataclass(frozen=True)
class AppConfig:
    """Central configuration for DocMind AI."""

    page_title: str = "DocMind AI"
    page_icon: str = "🧠"
    layout: str = "centered"


@dataclass(frozen=True)
class ModelConfig:
    """Configuration for the OpenAI language model."""

    model: str = "gpt-4o-mini"
    temperature: float = 0.2
    max_tokens: int = 1000
    system_prompt: str = (
        "You are a precise document analysis assistant. "
        "Answer the user's question using only the information present in the "
        "provided document. If the answer cannot be found in the document, "
        "say so clearly rather than speculating."
    )


app_config = AppConfig()
model_config = ModelConfig()