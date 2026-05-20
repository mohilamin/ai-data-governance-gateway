from __future__ import annotations

import pandas as pd

from src.ingestion.loaders import load_raw_tables, load_requests
from src.storage.duckdb_store import write_tables


def load_warehouse(extra_tables: dict[str, pd.DataFrame] | None = None) -> None:
    tables = load_raw_tables()
    tables["ai_agent_requests"] = load_requests()
    if extra_tables:
        tables.update(extra_tables)
    write_tables("data/warehouse/ai_governance_gateway.duckdb", tables)
