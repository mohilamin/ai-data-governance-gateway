from __future__ import annotations

import pandas as pd

from src.common.paths import project_path

RAW_TABLES = [
    "customers",
    "accounts",
    "invoices",
    "payments",
    "refunds",
    "support_tickets",
    "sales_opportunities",
    "employees",
    "departments",
    "metrics_catalog",
    "documents",
]


def load_raw_tables() -> dict[str, pd.DataFrame]:
    frames: dict[str, pd.DataFrame] = {}
    for table in RAW_TABLES:
        path = project_path(f"data/raw/{table}.csv")
        if not path.exists():
            raise FileNotFoundError(f"Missing raw dataset: {path}")
        frames[table] = pd.read_csv(path)
    return frames


def load_requests() -> pd.DataFrame:
    path = project_path("data/requests/ai_agent_requests.csv")
    if not path.exists():
        raise FileNotFoundError(f"Missing AI request file: {path}")
    return pd.read_csv(path)
