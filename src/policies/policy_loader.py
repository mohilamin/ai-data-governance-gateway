from __future__ import annotations

from src.common.config import load_yaml


def load_access_policies() -> dict:
    return load_yaml("config/access_policies.yaml")
