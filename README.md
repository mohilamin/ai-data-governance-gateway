# AI Data Access Governance + Policy Enforcement Gateway

<!-- REPOSITORY_POLISH_START -->
## Why I Built This

I built this to model how an enterprise could approve, deny, explain, and audit AI data access requests before sensitive data reaches an AI system.

The key challenge I wanted to capture was the part that usually gets hidden in simple demos: how data, signals, decisions, constraints, evidence, and operating risk move through a system that someone else could inspect and run locally.

I intentionally kept this version local and synthetic because the goal is to make the architecture and tradeoffs reviewable without external services, private data, paid APIs, or cloud setup.

## Real Business Problem

AI applications need access to enterprise data, but unrestricted access creates policy, privacy, audit, and business-risk problems.

This matters because production teams do not only need outputs. They need evidence, ownership, repeatable validation, failure modes, and a path from local prototype to governed production system.

## What This Project Proves

- policy-as-code thinking
- AI governance workflow design
- risk scoring
- audit logging
- API/dashboard serving
- testable data platform architecture
- production-style data pipeline design
- synthetic but realistic data modeling
- scorecard generation
- testable architecture
- honest limitation framing

## Architecture In Plain English

Synthetic access requests enter a policy gateway, are evaluated against governance constraints, scored for risk, logged for audit, and served through API and dashboard views.

The important pattern is that inputs are not just transformed into outputs. They are turned into scored, documented artifacts that can be reviewed by operators, analysts, engineers, and business stakeholders.

## Key Design Decisions

- Synthetic data keeps the repo safe to run and share publicly.
- Deterministic local logic makes validation repeatable without paid APIs.
- DuckDB or local artifacts provide warehouse-style inspection without cloud setup.
- FastAPI shows how the system could be served as a service layer.
- Streamlit gives reviewers a fast way to inspect the outputs visually.
- Scorecards make quality, risk, reliability, or readiness measurable.
- Tests and Ruff keep the repo from being only documentation.
- Docker/CI files show the intended deployment shape without claiming production readiness.

See [docs/design-decisions.md](docs/design-decisions.md) for the detailed tradeoff record.

## Validation Evidence

Latest validation run: 2026-06-02.

- Pipeline: passed
- Pytest: passed (57 tests)
- Ruff: passed
- Repository quality docs check: passed
- Detailed command output is recorded in [docs/validation-log.md](docs/validation-log.md).

## Generated Artifacts To Inspect

- access decision records
- policy evaluation outputs
- risk scorecards
- audit logs
- FastAPI endpoints
- Streamlit dashboard

## How To Review This Repo

Recruiter / hiring manager:
- Read this README first.
- Review [docs/recruiter-summary.md](docs/recruiter-summary.md) if present.
- Check [docs/validation-log.md](docs/validation-log.md).
- Use [docs/repo-review-guide.md](docs/repo-review-guide.md) for the quickest path.

Senior engineer:
- Review the architecture docs.
- Inspect the `src/` modules.
- Inspect tests and generated scorecards.
- Read [docs/design-decisions.md](docs/design-decisions.md) and [docs/tradeoffs-and-simplifications.md](docs/tradeoffs-and-simplifications.md).

Interview path:
- Run the pipeline command from the validation log.
- Launch the dashboard or API if this repo includes them.
- Explain one design decision and one simplification honestly.

## Known Limitations

- Synthetic data only.
- Local prototype rather than deployed production system.
- Deterministic rules or simulations where a production system may use live models, streaming data, or enterprise integrations.
- No real sensitive data is used.
- No authentication, RBAC, secrets management, or production security boundary unless explicitly stated elsewhere in the repo.
- External systems are simulated instead of connected live.

## Production Roadmap

- connect to real identity provider and data catalog
- enforce RBAC and tenant policy
- integrate with approval systems
- stream audit logs to SIEM
- deploy behind authenticated API gateway

See [docs/production-roadmap.md](docs/production-roadmap.md) for the staged roadmap.
<!-- REPOSITORY_POLISH_END -->


![Python 3.12](https://img.shields.io/badge/Python-3.12-blue)
![DuckDB](https://img.shields.io/badge/warehouse-DuckDB-yellow)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688)
![Streamlit](https://img.shields.io/badge/dashboard-Streamlit-FF4B4B)
![Tests](https://img.shields.io/badge/tests-pytest-green)
![Ruff](https://img.shields.io/badge/lint-ruff-purple)

## Executive Summary

This project simulates one of the most important enterprise AI infrastructure problems: how to let AI agents access business data safely.

A basic AI project asks: "Can the assistant answer a question?"

This project asks: "Should the assistant be allowed to access this data, at this level of detail, for this user, under this policy, with this audit trail?"

This project demonstrates the AI data governance mindset: do not just connect AI to data — control what it can access, explain every decision, and audit every request.

## Business Problem

Large enterprises want AI assistants connected to enterprise data: customers, invoices, payments, sales opportunities, support tickets, contracts, operational metrics, and documents.

But AI access creates risk:

- PII leakage
- Financial data exposure
- Raw customer extraction
- Prompt injection
- Unapproved metric usage
- Cross-domain data leakage
- Excessive access
- Stale or uncertified data retrieval
- Untraceable AI behavior
- Governance and compliance violations

## What Was Built

This repository builds a local, deterministic AI data governance gateway. It generates synthetic enterprise data, classifies sensitive fields, evaluates synthetic AI-agent requests against policy-as-code rules, applies masking and filtering, blocks unsafe requests, detects prompt-injection and exfiltration risks, writes audit logs, creates incidents, and exposes evidence through API and dashboard layers.

## Architecture

```mermaid
flowchart LR
    A["Synthetic Enterprise Data"] --> B["DuckDB Warehouse"]
    A --> C["Data Classification"]
    D["Synthetic AI Requests"] --> E["Policy Engine"]
    C --> E
    F["Prompt Injection Detector"] --> E
    G["Exfiltration + Unsafe Query Checks"] --> E
    E --> H{"Decision"}
    H --> I["Allow"]
    H --> J["Mask / Aggregate"]
    H --> K["Deny / Require Approval / Warn"]
    J --> L["Masked Outputs"]
    K --> M["Blocked Request Report"]
    E --> N["Audit Log"]
    N --> O["Governance Incidents"]
    O --> P["Risk Scorecards"]
    P --> Q["FastAPI + Streamlit"]
```

## Access Decision Flow

```mermaid
flowchart TD
    A["AI Request"] --> B["Resolve Role + Department"]
    B --> C["Validate Purpose + Justification"]
    C --> D["Classify Requested Columns"]
    D --> E["Check Dataset, Role, Purpose, Row Limit"]
    E --> F["Detect Prompt Injection / Exfiltration"]
    F --> G["Apply Masking + Row Filters"]
    G --> H["Decision Record + Explanation"]
    H --> I["Audit Log + Incident if Needed"]
```

## Evidence Generated by the Pipeline

- `data/classified/data_classification_inventory.csv`: sensitivity tags for datasets and fields.
- `data/decisions/ai_query_decision_history.csv`: every request decision with reasons, risk score, and triggered policies.
- `data/blocked/blocked_query_report.csv`: denied, approval-required, and high-risk requests.
- `data/masked/masked_query_results.csv`: sample masked outputs for approved masked requests.
- `data/audit/ai_access_audit_log.csv`: auditable access decision history.
- `data/incidents/governance_incidents.csv`: governance incidents created from blocked or risky requests.
- `data/scorecards/policy_violation_report.json/csv`: policy violations by type and role.
- `data/scorecards/pii_exposure_report.json/csv`: sensitive-field exposure and masking evidence.
- `data/scorecards/prompt_injection_detection_report.json/csv`: prompt attack detection evidence.
- `data/scorecards/least_privilege_report.json/csv`: role and request overreach scoring.
- `data/scorecards/governance_risk_scorecard.json/csv`: overall AI access governance risk.
- `data/scorecards/ai_access_summary.json/csv`: executive summary of allow, mask, deny, warn, and approval outcomes.

## How To Run

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m src.data_generation.generate_enterprise_data
python -m src.data_generation.generate_ai_requests
python -m src.pipeline.run_all
python -m pytest
python -m ruff check .

streamlit run src/dashboard/app.py
uvicorn src.api.main:app --reload
```

## API

Endpoints include:

- `GET /health`
- `GET /governance-summary`
- `GET /classified-data`
- `GET /policies`
- `GET /access-decisions`
- `GET /blocked-requests`
- `GET /audit-log`
- `GET /incidents`
- `GET /scorecards`
- `GET /least-privilege`
- `GET /prompt-injection-report`
- `POST /evaluate-request`
- `POST /simulate-ai-request`

## Dashboard

The Streamlit dashboard includes Executive Overview, AI Request Decision History, Policy Violations, Classified Data Inventory, PII Exposure Risk, Prompt Injection Detection, Masked vs Blocked Requests, Least Privilege Review, Governance Incidents, Policy Lineage, and Request Evaluation Lab.

## Known Limitations

- Synthetic data only
- Local DuckDB instead of an enterprise warehouse
- Deterministic policy rules
- Simulated AI-agent requests instead of live LLM tool calls
- No cloud deployment
- No authentication
- No real identity provider integration
- No Unity Catalog, Immuta, Privacera, or Purview integration yet

## Future Enhancements

- OpenPolicyAgent integration
- Databricks Unity Catalog simulation
- Snowflake masking policy version
- Immuta/Privacera-style policy model
- Microsoft Purview/OpenMetadata integration
- LangChain/LlamaIndex tool-calling gateway
- Vector/RAG retrieval policy enforcement
- Real identity provider integration
- Row-level security by user attributes
- Slack/SIEM incident alerts
- Cloud deployment

## STAR Story

### Situation
Enterprises want AI agents to query internal data, but raw data access can expose PII, financial information, sensitive business metrics, and confidential operational details.

### Task
Build a governance gateway that evaluates AI-agent data requests, enforces access policies, applies masking, blocks unsafe requests, detects prompt attacks, and records auditable decisions.

### Action
Created synthetic enterprise data, sensitivity classification, YAML policy rules, access evaluator, masking engine, prompt-injection detector, audit logger, governance incident workflow, risk scorecards, API endpoints, dashboard views, tests, and CI/CD.

### Result
Produced a reproducible portfolio project that demonstrates how enterprise AI data access can be governed, audited, masked, scored, and safely exposed.

## Project Status

V0.1: Working baseline.

<!-- FUTURE_ENHANCEMENT_SCORECARD_START -->
## Future Enhancement Readiness

I added a small readiness scorecard so the production roadmap is not just prose. The check reads `config/future_enhancements.json`, verifies the repo has the expected roadmap/review artifacts, and writes:

- `data/scorecards/future_enhancement_readiness.json`
- `data/scorecards/future_enhancement_readiness.csv`

Run it with:

```bash
python scripts/generate_future_enhancement_scorecard.py
```

This is a local planning signal, not a claim that the repository is production-ready.
<!-- FUTURE_ENHANCEMENT_SCORECARD_END -->

