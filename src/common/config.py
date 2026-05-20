from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from src.common.paths import project_path


def load_yaml(path: str | Path) -> dict[str, Any]:
    full = project_path(str(path)) if not isinstance(path, Path) else path
    return yaml.safe_load(full.read_text(encoding="utf-8")) or {}
