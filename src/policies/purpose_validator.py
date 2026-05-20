from __future__ import annotations


def has_business_justification(value: str | float | None) -> bool:
    return bool(isinstance(value, str) and value.strip())
