from __future__ import annotations

import json

import pandas as pd
import streamlit as st

from src.common.paths import project_path


def _csv(path: str) -> pd.DataFrame:
    full = project_path(path)
    return pd.read_csv(full) if full.exists() else pd.DataFrame()


def _json(path: str) -> dict:
    full = project_path(path)
    return json.loads(full.read_text(encoding="utf-8")) if full.exists() else {}


st.set_page_config(page_title="AI Data Governance Gateway", layout="wide")
st.title("AI Data Access Governance + Policy Enforcement Gateway")
summary = _json("data/scorecards/ai_access_summary.json")
risk = _json("data/scorecards/governance_risk_scorecard.json")

tabs = st.tabs(
    [
        "Executive Overview",
        "AI Request Decision History",
        "Policy Violations",
        "Classified Data Inventory",
        "PII Exposure Risk",
        "Prompt Injection Detection",
        "Masked vs Blocked Requests",
        "Least Privilege Review",
        "Governance Incidents",
        "Policy Lineage",
        "Request Evaluation Lab",
    ]
)

with tabs[0]:
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Requests", summary.get("total_requests", 0))
    c2.metric("Blocked / Review", summary.get("blocked_or_review_requests", 0))
    c3.metric("Average Risk", summary.get("average_risk_score", 0))
    c4.metric("Governance Score", risk.get("governance_risk_score", 0))
with tabs[1]:
    st.dataframe(_csv("data/decisions/ai_query_decision_history.csv"), use_container_width=True)
with tabs[2]:
    st.dataframe(_csv("data/scorecards/policy_violation_report.csv"), use_container_width=True)
with tabs[3]:
    st.dataframe(_csv("data/classified/data_classification_inventory.csv"), use_container_width=True)
with tabs[4]:
    st.json(_json("data/scorecards/pii_exposure_report.json"))
with tabs[5]:
    st.json(_json("data/scorecards/prompt_injection_detection_report.json"))
with tabs[6]:
    st.subheader("Masked")
    st.dataframe(_csv("data/masked/masked_query_results.csv"), use_container_width=True)
    st.subheader("Blocked")
    st.dataframe(_csv("data/blocked/blocked_query_report.csv"), use_container_width=True)
with tabs[7]:
    st.dataframe(_csv("data/scorecards/least_privilege_report.csv"), use_container_width=True)
with tabs[8]:
    st.dataframe(_csv("data/incidents/governance_incidents.csv"), use_container_width=True)
with tabs[9]:
    st.json(_json("data/audit/policy_lineage.json"))
with tabs[10]:
    st.write("Use the FastAPI `/evaluate-request` endpoint for live request simulation.")
