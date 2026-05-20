from __future__ import annotations

import pandas as pd

from src.common.paths import ensure_dir, project_path
from src.common.time import utc_now_iso
from src.policies.policy_engine import evaluate_requests


def create_decision_history(requests: pd.DataFrame, inventory: pd.DataFrame) -> pd.DataFrame:
    decisions = evaluate_requests(requests, inventory)
    decisions.insert(0, "decision_id", [f"DEC-{index:04d}" for index in range(1, len(decisions) + 1)])
    decisions["decision_timestamp"] = utc_now_iso()
    out = ensure_dir(project_path("data/decisions"))
    decisions.to_csv(out / "ai_query_decision_history.csv", index=False)
    blocked = decisions.loc[decisions["decision"].isin(["deny", "require_approval", "warn"])].copy()
    ensure_dir(project_path("data/blocked"))
    blocked.to_csv(project_path("data/blocked/blocked_query_report.csv"), index=False)
    return decisions
