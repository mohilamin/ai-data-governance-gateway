# Metrics

- Governance risk score: `100 - average_request_risk_score - incident_rate * 0.5`.
- PII exposure prevented: requests with denied sensitive fields plus requests with masked sensitive fields.
- Prompt injection block rate: prompt-injection requests denied divided by prompt-injection requests detected.
- Least privilege score: `100 - risk_score - requested_column_count`, clipped at zero.
