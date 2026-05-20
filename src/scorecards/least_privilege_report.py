from __future__ import annotations

import json

import pandas as pd

from src.common.paths import ensure_dir, project_path


def write_least_privilege_report(requests: pd.DataFrame, decisions: pd.DataFrame) -> pd.DataFrame:
    merged = requests.merge(decisions[["request_id", "risk_score", "decision"]], on="request_id", how="left")
    merged["requested_column_count"] = merged["requested_columns"].map(lambda value: len(str(value).split(",")))
    merged["least_privilege_score"] = (100 - merged["risk_score"] - merged["requested_column_count"].clip(upper=10)).clip(lower=0)
    report = merged[["request_id", "user_role", "requested_dataset", "requested_column_count", "decision", "least_privilege_score"]]
    out = ensure_dir(project_path("data/scorecards"))
    report.to_csv(out / "least_privilege_report.csv", index=False)
    payload = {
        "average_least_privilege_score": round(float(report["least_privilege_score"].mean()), 2),
        "rows": report.to_dict(orient="records"),
    }
    (out / "least_privilege_report.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return report
