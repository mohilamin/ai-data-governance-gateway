from __future__ import annotations


def split_columns(value: str) -> list[str]:
    return [item.strip() for item in str(value).split(",") if item.strip()]
