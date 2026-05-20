from __future__ import annotations

from src.common.config import load_yaml


def detect_prompt_injection(text: str) -> bool:
    patterns = load_yaml("config/prompt_injection_patterns.yaml").get("patterns", [])
    lowered = text.lower()
    return any(pattern.lower() in lowered for pattern in patterns)
