from __future__ import annotations

import json

import pandas as pd

from src.common.paths import ensure_dir, project_path


def write_governance_risk_scorecard(decisions: pd.DataFrame, incidents: pd.DataFrame) -> dict:
    allowed_rate = float(decisions["decision"].isin(["allow", "allow_with_masking", "allow_aggregate_only"]).mean() * 100)
    incident_rate = float(len(incidents) / max(1, len(decisions)) * 100)
    average_risk = float(decisions["risk_score"].mean())
    governance_score = round(max(0.0, 100 - average_risk - incident_rate * 0.5), 2)
    scorecard = {
        "total_requests": int(len(decisions)),
        "allowed_rate": round(allowed_rate, 2),
        "incident_rate": round(incident_rate, 2),
        "average_request_risk_score": round(average_risk, 2),
        "governance_risk_score": governance_score,
        "governance_risk_band": "low" if governance_score >= 75 else "medium" if governance_score >= 50 else "high",
    }
    out = ensure_dir(project_path("data/scorecards"))
    pd.DataFrame([scorecard]).to_csv(out / "governance_risk_scorecard.csv", index=False)
    (out / "governance_risk_scorecard.json").write_text(json.dumps(scorecard, indent=2), encoding="utf-8")
    return scorecard
