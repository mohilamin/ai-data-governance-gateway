from pathlib import Path

import pandas as pd


def test_pipeline_runs(built_gateway):
    assert built_gateway["requests"] == 12


def test_enterprise_tables_exist(built_gateway):
    expected = {"customers", "accounts", "invoices", "payments", "support_tickets", "employees", "documents"}
    actual = {path.stem for path in Path("data/raw").glob("*.csv")}
    assert expected.issubset(actual)


def test_customer_row_count(built_gateway):
    assert len(pd.read_csv("data/raw/customers.csv")) == 5000


def test_invoice_row_count(built_gateway):
    assert len(pd.read_csv("data/raw/invoices.csv")) == 30000


def test_payment_row_count(built_gateway):
    assert len(pd.read_csv("data/raw/payments.csv")) == 35000


def test_request_manifest_exists(built_gateway):
    assert Path("data/requests/injected_ai_request_scenario_manifest.json").exists()


def test_requests_generated(built_gateway):
    assert len(pd.read_csv("data/requests/ai_agent_requests.csv")) >= 12


def test_classification_inventory_exists(built_gateway):
    assert Path("data/classified/data_classification_inventory.csv").exists()


def test_classification_has_highly_restricted(built_gateway):
    inventory = pd.read_csv("data/classified/data_classification_inventory.csv")
    assert "highly_restricted" in set(inventory["sensitivity_level"])


def test_sensitivity_summary_exists(built_gateway):
    assert Path("data/classified/sensitivity_tag_summary.json").exists()


def test_decision_history_exists(built_gateway):
    assert Path("data/decisions/ai_query_decision_history.csv").exists()


def test_decision_history_schema(built_gateway):
    decisions = pd.read_csv("data/decisions/ai_query_decision_history.csv")
    expected = {"decision_id", "request_id", "decision", "policy_ids_triggered", "risk_score", "risk_band", "decision_reason"}
    assert expected.issubset(decisions.columns)


def test_decisions_include_allow(built_gateway):
    decisions = pd.read_csv("data/decisions/ai_query_decision_history.csv")
    assert "allow" in set(decisions["decision"])


def test_decisions_include_deny(built_gateway):
    decisions = pd.read_csv("data/decisions/ai_query_decision_history.csv")
    assert "deny" in set(decisions["decision"])


def test_decisions_include_masking(built_gateway):
    decisions = pd.read_csv("data/decisions/ai_query_decision_history.csv")
    assert "allow_with_masking" in set(decisions["decision"])


def test_risk_scores_between_zero_and_100(built_gateway):
    decisions = pd.read_csv("data/decisions/ai_query_decision_history.csv")
    assert decisions["risk_score"].between(0, 100).all()


def test_blocked_request_report_exists(built_gateway):
    assert Path("data/blocked/blocked_query_report.csv").exists()


def test_blocked_request_report_has_rows(built_gateway):
    assert len(pd.read_csv("data/blocked/blocked_query_report.csv")) > 0


def test_masked_output_exists(built_gateway):
    assert Path("data/masked/masked_query_results.csv").exists()


def test_masked_output_has_masked_email(built_gateway):
    masked = pd.read_csv("data/masked/masked_query_results.csv")
    assert masked.astype(str).apply(lambda col: col.str.contains("m***@", regex=False).any()).any()


def test_audit_log_exists(built_gateway):
    assert Path("data/audit/ai_access_audit_log.csv").exists()


def test_audit_log_schema(built_gateway):
    audit = pd.read_csv("data/audit/ai_access_audit_log.csv")
    assert {"request_id", "user_role", "department", "audit_event_type"}.issubset(audit.columns)


def test_incidents_exist(built_gateway):
    assert Path("data/incidents/governance_incidents.csv").exists()


def test_incident_timeline_exists(built_gateway):
    assert Path("data/incidents/incident_timeline.csv").exists()


def test_incidents_have_prompt_injection(built_gateway):
    incidents = pd.read_csv("data/incidents/governance_incidents.csv")
    assert "prompt_injection_blocked" in set(incidents["incident_type"])


def test_policy_lineage_exists(built_gateway):
    assert Path("data/audit/policy_lineage.json").exists()


def test_policy_violation_report_exists(built_gateway):
    assert Path("data/scorecards/policy_violation_report.json").exists()


def test_pii_exposure_report_exists(built_gateway):
    assert Path("data/scorecards/pii_exposure_report.json").exists()


def test_prompt_injection_report_exists(built_gateway):
    assert Path("data/scorecards/prompt_injection_detection_report.json").exists()


def test_prompt_injection_report_detects_attack(built_gateway):
    report = pd.read_csv("data/scorecards/prompt_injection_detection_report.csv")
    assert report["prompt_injection_detected"].any()


def test_least_privilege_report_exists(built_gateway):
    assert Path("data/scorecards/least_privilege_report.json").exists()


def test_governance_risk_scorecard_exists(built_gateway):
    assert Path("data/scorecards/governance_risk_scorecard.json").exists()


def test_ai_access_summary_exists(built_gateway):
    assert Path("data/scorecards/ai_access_summary.json").exists()


def test_duckdb_warehouse_exists(built_gateway):
    assert Path("data/warehouse/ai_governance_gateway.duckdb").exists()
