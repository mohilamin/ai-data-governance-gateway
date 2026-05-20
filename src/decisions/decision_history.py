from __future__ import annotations

import pandas as pd

from src.common.paths import project_path


def load_decision_history() -> pd.DataFrame:
    return pd.read_csv(project_path("data/decisions/ai_query_decision_history.csv"))
