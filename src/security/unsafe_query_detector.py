from __future__ import annotations


def detect_unsafe_join(query_text: str) -> bool:
    lowered = query_text.lower()
    return " join " in f" {lowered} " and ("customers" in lowered or "payments" in lowered)
