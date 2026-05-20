from __future__ import annotations

import json

import pandas as pd

from src.common.paths import ensure_dir, project_path


def write_policy_violation_report(decisions: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for policy_id in ["POL-001", "POL-002", "POL-003", "POL-004", "POL-005", "POL-006", "POL-007", "POL-008"]:
        count = int(decisions["policy_ids_triggered"].fillna("").str.contains(policy_id, regex=False).sum())
        rows.append({"policy_id": policy_id, "violation_or_trigger_count": count})
    report = pd.DataFrame(rows)
    out = ensure_dir(project_path("data/scorecards"))
    report.to_csv(out / "policy_violation_report.csv", index=False)
    payload = {"total_policy_triggers": int(report["violation_or_trigger_count"].sum()), "policies": rows}
    (out / "policy_violation_report.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return report
