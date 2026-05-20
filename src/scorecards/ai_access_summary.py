from __future__ import annotations

import json

import pandas as pd

from src.common.paths import ensure_dir, project_path


def write_ai_access_summary(decisions: pd.DataFrame) -> dict:
    summary = {
        "total_requests": int(len(decisions)),
        "allowed_requests": int(decisions["decision"].isin(["allow", "allow_with_masking", "allow_aggregate_only"]).sum()),
        "blocked_or_review_requests": int(decisions["decision"].isin(["deny", "require_approval", "warn"]).sum()),
        "average_risk_score": round(float(decisions["risk_score"].mean()), 2),
        "critical_risk_requests": int((decisions["risk_band"] == "critical").sum()),
    }
    out = ensure_dir(project_path("data/scorecards"))
    pd.DataFrame([summary]).to_csv(out / "ai_access_summary.csv", index=False)
    (out / "ai_access_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary
