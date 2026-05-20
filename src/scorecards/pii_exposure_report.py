from __future__ import annotations

import json

import pandas as pd

from src.common.paths import ensure_dir, project_path


def write_pii_exposure_report(decisions: pd.DataFrame, inventory: pd.DataFrame) -> dict:
    pii_columns = inventory.loc[inventory["data_type"].isin(["pii", "employee"]), "column_name"].nunique()
    denied_pii = int(decisions["denied_columns"].fillna("").astype(str).ne("").sum())
    masked_pii = int(decisions["masked_columns"].fillna("").astype(str).ne("").sum())
    summary = {
        "classified_pii_or_employee_columns": int(pii_columns),
        "requests_with_denied_sensitive_columns": denied_pii,
        "requests_with_masked_sensitive_columns": masked_pii,
        "pii_exposure_prevented": denied_pii + masked_pii,
    }
    out = ensure_dir(project_path("data/scorecards"))
    pd.DataFrame([summary]).to_csv(out / "pii_exposure_report.csv", index=False)
    (out / "pii_exposure_report.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary
