from __future__ import annotations

import json

from src.common.config import load_yaml
from src.common.paths import ensure_dir, project_path


def write_policy_lineage() -> dict:
    policies = load_yaml("config/access_policies.yaml").get("policies", [])
    lineage = {
        "nodes": [{"id": policy["policy_id"], "label": policy["name"], "type": "policy"} for policy in policies],
        "edges": [
            {"source": policy["policy_id"], "target": "ai_query_decision_history", "relationship": "enforces"} for policy in policies
        ],
    }
    out = ensure_dir(project_path("data/audit"))
    (out / "policy_lineage.json").write_text(json.dumps(lineage, indent=2), encoding="utf-8")
    return lineage
