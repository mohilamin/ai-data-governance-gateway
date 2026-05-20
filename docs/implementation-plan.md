# Implementation Plan

## Phase 1: Foundation

Create the repository structure, public README, AGENTS instructions, Python project files, Docker, CI, Makefile, and YAML configs for data classification, policy-as-code, masking, prompt-injection patterns, request scenarios, and governance risk scoring.

## Phase 2: Synthetic Enterprise Data

Generate deterministic synthetic datasets for customers, accounts, invoices, payments, refunds, support tickets, sales opportunities, employees, departments, metrics catalog, and documents. Load them into a local DuckDB warehouse.

## Phase 3: AI Request Simulation

Generate synthetic AI-agent request scenarios that include safe aggregate requests, masked customer access, raw PII denial, cross-domain denial, prompt injection, exfiltration attempts, uncertified metric requests, stale-data warnings, and missing-justification cases.

## Phase 4: Classification, Security, and Policy Engine

Classify columns by sensitivity level and data type. Detect PII-like columns and prompt-injection patterns. Evaluate every request against role, purpose, department, row-limit, masking, certification, and semantic-authorization policies.

## Phase 5: Decisions, Masking, Audit, and Incidents

Write access decision history, masked outputs, blocked reports, audit logs, governance incidents, incident timelines, and policy lineage evidence.

## Phase 6: Scorecards, API, Dashboard, and Tests

Generate governance risk, policy violation, PII exposure, prompt-injection, least-privilege, and AI access summary scorecards. Expose evidence through FastAPI and Streamlit. Add pytest coverage for generation, classification, policy, masking, security, audit, scorecards, API, and full pipeline.
