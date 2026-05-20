# Demo Script

## 0:00-0:30 Business Problem
Explain why AI agents cannot receive unrestricted data access.

## 0:30-1:00 Synthetic Data and Request Scenarios
Run `python -m src.data_generation.generate_enterprise_data` and `python -m src.data_generation.generate_ai_requests`.

## 1:00-1:45 Policy Evaluation
Run `python -m src.pipeline.run_all` and show decision history, masked outputs, and blocked requests.

## 1:45-2:30 Audit and Incidents
Show audit logs, governance incidents, policy lineage, and scorecards.

## 2:30-3:00 API and Dashboard
Launch `uvicorn src.api.main:app --reload` and `streamlit run src/dashboard/app.py`.
