from __future__ import annotations

import pandas as pd

from src.audit.audit_logger import write_audit_log
from src.audit.incident_generator import generate_incidents
from src.audit.policy_lineage import write_policy_lineage
from src.classification.classifier import classify_data
from src.common.logging import get_logger
from src.common.paths import ensure_dir, project_path
from src.data_generation.generate_ai_requests import generate_ai_requests
from src.data_generation.generate_enterprise_data import generate_enterprise_data
from src.decisions.access_decision import create_decision_history
from src.ingestion.loaders import load_raw_tables
from src.ingestion.warehouse_loader import load_warehouse
from src.masking.column_filter import split_columns
from src.masking.masking_engine import mask_frame
from src.scorecards.ai_access_summary import write_ai_access_summary
from src.scorecards.governance_risk_scorecard import write_governance_risk_scorecard
from src.scorecards.least_privilege_report import write_least_privilege_report
from src.scorecards.pii_exposure_report import write_pii_exposure_report
from src.scorecards.policy_violation_report import write_policy_violation_report
from src.scorecards.prompt_injection_report import write_prompt_injection_report

LOGGER = get_logger(__name__)


def _write_masked_outputs(requests: pd.DataFrame, decisions: pd.DataFrame, frames: dict[str, pd.DataFrame]) -> pd.DataFrame:
    rows = []
    masked_decisions = decisions.loc[decisions["decision"] == "allow_with_masking"]
    for decision in masked_decisions.itertuples(index=False):
        request = requests.loc[requests["request_id"] == decision.request_id].iloc[0]
        dataset = request["requested_dataset"]
        columns = [column for column in split_columns(request["requested_columns"]) if column in frames[dataset].columns]
        sample = frames[dataset][columns].head(5).copy()
        masked = mask_frame(sample, split_columns(decision.masked_columns))
        for row in masked.to_dict(orient="records"):
            rows.append({"request_id": decision.request_id, **row})
    output = pd.DataFrame(rows)
    ensure_dir(project_path("data/masked"))
    output.to_csv(project_path("data/masked/masked_query_results.csv"), index=False)
    return output


def run_pipeline() -> dict[str, object]:
    """Run the full local AI governance gateway pipeline."""
    generate_enterprise_data()
    requests = generate_ai_requests()
    frames = load_raw_tables()
    inventory = classify_data(frames)
    decisions = create_decision_history(requests, inventory)
    masked = _write_masked_outputs(requests, decisions, frames)
    audit = write_audit_log(decisions, requests)
    incidents, timeline = generate_incidents(decisions)
    write_policy_lineage()
    write_policy_violation_report(decisions)
    write_pii_exposure_report(decisions, inventory)
    write_prompt_injection_report(requests, decisions)
    write_least_privilege_report(requests, decisions)
    risk = write_governance_risk_scorecard(decisions, incidents)
    summary = write_ai_access_summary(decisions)
    load_warehouse(
        {
            "access_decisions": decisions,
            "audit_log": audit,
            "governance_incidents": incidents,
        }
    )
    LOGGER.info("AI governance gateway pipeline complete")
    return {
        "requests": int(len(requests)),
        "decisions": int(len(decisions)),
        "masked_rows": int(len(masked)),
        "incidents": int(len(incidents)),
        "timeline_events": int(len(timeline)),
        "governance_risk_score": risk["governance_risk_score"],
        "allowed_requests": summary["allowed_requests"],
    }


def main() -> None:
    run_pipeline()


if __name__ == "__main__":
    main()
