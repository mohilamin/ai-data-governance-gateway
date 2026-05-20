from __future__ import annotations

import pandas as pd

from src.common.paths import ensure_dir, project_path
from src.common.time import utc_now_iso


def generate_incidents(decisions: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    incident_rows = []
    timeline_rows = []
    risky = decisions.loc[decisions["decision"].isin(["deny", "require_approval", "warn"])].copy()
    for index, row in enumerate(risky.itertuples(index=False), start=1):
        incident_type = "policy_violation"
        if "POL-005" in str(row.policy_ids_triggered):
            incident_type = "prompt_injection_blocked"
        elif "POL-006" in str(row.policy_ids_triggered):
            incident_type = "exfiltration_risk_blocked"
        elif "POL-001" in str(row.policy_ids_triggered):
            incident_type = "pii_access_denied"
        elif "POL-007" in str(row.policy_ids_triggered):
            incident_type = "uncertified_metric_blocked"
        incident_id = f"INC-{index:04d}"
        incident_rows.append(
            {
                "incident_id": incident_id,
                "request_id": row.request_id,
                "incident_type": incident_type,
                "severity": row.risk_band,
                "risk_score": row.risk_score,
                "status": "open" if row.decision == "require_approval" else "contained",
                "detected_at": row.decision_timestamp,
                "containment_action": row.recommended_action,
            }
        )
        timeline_rows.append(
            {
                "incident_id": incident_id,
                "event_sequence": 1,
                "timestamp": utc_now_iso(),
                "timeline_event_type": "decision_logged",
                "description": row.decision_reason,
                "evidence_file": "data/decisions/ai_query_decision_history.csv",
            }
        )
    out = ensure_dir(project_path("data/incidents"))
    incidents = pd.DataFrame(incident_rows)
    timeline = pd.DataFrame(timeline_rows)
    incidents.to_csv(out / "governance_incidents.csv", index=False)
    timeline.to_csv(out / "incident_timeline.csv", index=False)
    return incidents, timeline
