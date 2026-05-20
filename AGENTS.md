# AGENTS.md

You are building a production-style Data Engineering + AI Governance + Data Security project.

Project name:
AI Data Access Governance + Policy Enforcement Gateway

Primary goal:
Build a local enterprise AI data access governance gateway that simulates how AI agents request enterprise data, how policies are evaluated, how sensitive data is masked or blocked, and how audit/incident evidence is generated.

## Build Principles

- Write clean, modular, production-style Python.
- Use Python 3.12.
- Use type hints.
- Use structured logging.
- Use synthetic data only.
- Do not require external services in V0.1.
- Keep V0.1 deterministic and locally runnable.
- Every access decision must include an explanation.
- Every blocked request must include policy reasons.
- Every masked response must identify the applied masking policy.
- Every major pipeline stage must have tests.

## Commit Message Requirements

- Do not use generic AI-like commit messages.
- Use human, professional, scoped commit messages.
- Prefer Conventional Commit style.
- Final commit message should clearly describe the actual work completed.

## Definition of Done

Code runs locally, tests pass, ruff passes, README is updated, classification inventory exists, AI request scenarios exist, policies exist, masked output exists, blocked request report exists, audit logs exist, governance incidents exist, scorecards exist, API and dashboard can run, and no real sensitive data is used.
