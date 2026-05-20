from __future__ import annotations

import json

import pandas as pd

from src.classification.sensitivity_tags import classify_column
from src.common.paths import ensure_dir, project_path
from src.ingestion.loaders import load_raw_tables


def classify_data(frames: dict[str, pd.DataFrame] | None = None) -> pd.DataFrame:
    tables = frames or load_raw_tables()
    rows = []
    for table_name, frame in tables.items():
        for column in frame.columns:
            sensitivity_level, data_type = classify_column(column)
            rows.append(
                {
                    "dataset": table_name,
                    "column_name": column,
                    "sensitivity_level": sensitivity_level,
                    "data_type": data_type,
                    "masking_required": sensitivity_level in {"restricted", "highly_restricted"},
                    "ai_access_allowed": sensitivity_level not in {"highly_restricted"},
                }
            )
    out = ensure_dir(project_path("data/classified"))
    inventory = pd.DataFrame(rows)
    inventory.to_csv(out / "data_classification_inventory.csv", index=False)
    summary = inventory.groupby(["sensitivity_level", "data_type"]).size().reset_index(name="column_count")
    payload = {"total_columns": int(len(inventory)), "summary": summary.to_dict(orient="records")}
    (out / "sensitivity_tag_summary.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return inventory
