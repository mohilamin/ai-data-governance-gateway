from __future__ import annotations

import json

import pandas as pd
from fastapi import FastAPI

from src.api.schemas import EvaluateRequest
from src.classification.classifier import classify_data
from src.common.config import load_yaml
from src.common.paths import project_path
from src.ingestion.loaders import load_raw_tables
from src.pipeline.run_all import run_pipeline
from src.policies.policy_engine import evaluate_request

app = FastAPI(title="AI Data Governance Gateway")


def _csv(path: str) -> list[dict]:
    full = project_path(path)
    if not full.exists():
        return []
    return pd.read_csv(full).to_dict(orient="records")


def _json(path: str) -> dict:
    full = project_path(path)
    if not full.exists():
        return {}
    return json.loads(full.read_text(encoding="utf-8"))


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "ai-data-governance-gateway"}


@app.get("/governance-summary")
def governance_summary() -> dict:
    return _json("data/scorecards/ai_access_summary.json")


@app.get("/classified-data")
def classified_data() -> list[dict]:
    return _csv("data/classified/data_classification_inventory.csv")


@app.get("/policies")
def policies() -> dict:
    return load_yaml("config/access_policies.yaml")


@app.get("/access-decisions")
def access_decisions() -> list[dict]:
    return _csv("data/decisions/ai_query_decision_history.csv")


@app.get("/blocked-requests")
def blocked_requests() -> list[dict]:
    return _csv("data/blocked/blocked_query_report.csv")


@app.get("/audit-log")
def audit_log() -> list[dict]:
    return _csv("data/audit/ai_access_audit_log.csv")


@app.get("/incidents")
def incidents() -> list[dict]:
    return _csv("data/incidents/governance_incidents.csv")


@app.get("/scorecards")
def scorecards() -> dict:
    return {
        "governance_risk": _json("data/scorecards/governance_risk_scorecard.json"),
        "ai_access_summary": _json("data/scorecards/ai_access_summary.json"),
        "pii_exposure": _json("data/scorecards/pii_exposure_report.json"),
    }


@app.get("/least-privilege")
def least_privilege() -> list[dict]:
    return _csv("data/scorecards/least_privilege_report.csv")


@app.get("/prompt-injection-report")
def prompt_injection_report() -> dict:
    return _json("data/scorecards/prompt_injection_detection_report.json")


@app.post("/evaluate-request")
def evaluate(payload: EvaluateRequest) -> dict:
    inventory_path = project_path("data/classified/data_classification_inventory.csv")
    inventory = pd.read_csv(inventory_path) if inventory_path.exists() else classify_data(load_raw_tables())
    return evaluate_request(payload.model_dump(), inventory)


@app.post("/simulate-ai-request")
def simulate_ai_request() -> dict[str, object]:
    return run_pipeline()
