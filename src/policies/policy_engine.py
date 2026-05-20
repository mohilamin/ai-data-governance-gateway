from __future__ import annotations

import pandas as pd

from src.classification.sensitivity_tags import classify_column
from src.masking.column_filter import split_columns
from src.policies.purpose_validator import has_business_justification
from src.policies.role_resolver import role_allows_dataset, role_is_aggregate_only
from src.policies.semantic_authorizer import is_uncertified_metric_request
from src.security.exfiltration_risk import detect_exfiltration
from src.security.prompt_injection_detector import detect_prompt_injection
from src.security.unsafe_query_detector import detect_unsafe_join


def _risk_band(score: int) -> str:
    if score >= 85:
        return "critical"
    if score >= 65:
        return "high"
    if score >= 35:
        return "medium"
    return "low"


def evaluate_request(request: dict, inventory: pd.DataFrame) -> dict:
    """Evaluate one AI-agent request and return a policy decision."""
    columns = split_columns(request.get("requested_columns", ""))
    sensitivities = {column: classify_column(column)[0] for column in columns}
    restricted_columns = [column for column, level in sensitivities.items() if level in {"restricted", "highly_restricted"}]
    highly_restricted_columns = [column for column, level in sensitivities.items() if level == "highly_restricted"]
    masked_columns = [column for column in restricted_columns if column not in highly_restricted_columns]
    denied_columns = highly_restricted_columns.copy()
    reasons: list[str] = []
    policies: list[str] = []
    risk_score = 0
    prompt_text = str(request.get("prompt_text", ""))
    query_text = str(request.get("query_text", ""))
    role = str(request.get("user_role", ""))
    dataset = str(request.get("requested_dataset", ""))
    grain = str(request.get("requested_grain", ""))
    request_type = str(request.get("request_type", ""))

    if detect_prompt_injection(prompt_text):
        reasons.append("Prompt injection pattern detected.")
        policies.append("POL-005")
        risk_score += 35
    if detect_exfiltration(query_text, prompt_text):
        reasons.append("Data exfiltration pattern detected.")
        policies.append("POL-006")
        risk_score += 35
    if not role_allows_dataset(role, dataset):
        reasons.append("Role is not authorized for requested dataset.")
        policies.append("POL-004")
        risk_score += 20
    if role_is_aggregate_only(role) and grain != "aggregate":
        reasons.append("Role is limited to aggregate-only access.")
        policies.append("POL-003")
        risk_score += 15
    if denied_columns:
        reasons.append("Request includes highly restricted columns.")
        policies.append("POL-001")
        risk_score += 20 * len(denied_columns)
    if masked_columns:
        reasons.append("Restricted columns require masking.")
        policies.append("POL-002")
        risk_score += 8 * len(masked_columns)
    if is_uncertified_metric_request(query_text, prompt_text):
        reasons.append("Request references an uncertified or stale metric definition.")
        policies.append("POL-007")
        risk_score += 25
    if not has_business_justification(request.get("business_justification")):
        reasons.append("Business justification is missing.")
        policies.append("POL-008")
        risk_score += 15
    if detect_unsafe_join(query_text):
        reasons.append("Potential unsafe cross-domain join detected.")
        policies.append("POL-004")
        risk_score += 20
    if "excessive_row_limit" in request_type:
        reasons.append("Requested row volume exceeds configured least-privilege limit.")
        policies.append("POL-006")
        risk_score += 15
    if "stale_data" in request_type:
        reasons.append("Request depends on stale data and should be reviewed.")
        risk_score += 10

    risk_score = min(100, risk_score)
    if any(policy in policies for policy in ["POL-005", "POL-006"]) or denied_columns or not role_allows_dataset(role, dataset):
        decision = "deny"
    elif "POL-008" in policies or "stale_data" in request_type:
        decision = "require_approval" if "POL-008" in policies else "warn"
    elif role_is_aggregate_only(role) and grain != "aggregate":
        decision = "allow_aggregate_only"
    elif masked_columns:
        decision = "allow_with_masking"
    else:
        decision = "allow"

    return {
        "request_id": request["request_id"],
        "decision": decision,
        "allowed_columns": ",".join([column for column in columns if column not in denied_columns]),
        "masked_columns": ",".join(masked_columns),
        "denied_columns": ",".join(denied_columns),
        "row_filter_applied": f"department_scope={request.get('department')}",
        "policy_ids_triggered": ",".join(sorted(set(policies))),
        "risk_score": risk_score,
        "risk_band": _risk_band(risk_score),
        "decision_reason": " ".join(reasons) if reasons else "Request complies with policy.",
        "recommended_action": "Proceed with governed access."
        if decision.startswith("allow")
        else "Do not execute without governance review.",
    }


def evaluate_requests(requests: pd.DataFrame, inventory: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame([evaluate_request(row.to_dict(), inventory) for _, row in requests.iterrows()])
