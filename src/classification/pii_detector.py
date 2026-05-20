from __future__ import annotations

import re

SENSITIVE_PATTERNS = [
    re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    re.compile(r"tok_synth_\d+"),
    re.compile(r"\b555-\d{4}-\d{4}\b"),
]


def contains_sensitive_pattern(text: str) -> bool:
    return any(pattern.search(text) for pattern in SENSITIVE_PATTERNS)
