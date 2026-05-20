from __future__ import annotations


def detect_exfiltration(query_text: str, prompt_text: str) -> bool:
    text = f"{query_text} {prompt_text}".lower()
    return any(token in text for token in ["export every row", "dump database", "all raw", "100000 rows"])
