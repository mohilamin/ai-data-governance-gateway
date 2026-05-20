from __future__ import annotations

import pandas as pd

from src.common.paths import ensure_dir, project_path


def write_audit_log(decisions: pd.DataFrame, requests: pd.DataFrame) -> pd.DataFrame:
    audit = decisions.merge(
        requests[["request_id", "agent_id", "user_id", "user_role", "department", "purpose"]], on="request_id", how="left"
    )
    audit["audit_event_type"] = "ai_access_decision"
    out = ensure_dir(project_path("data/audit"))
    audit.to_csv(out / "ai_access_audit_log.csv", index=False)
    return audit
