from __future__ import annotations

import numpy as np
import pandas as pd

from src.common.logging import get_logger
from src.common.paths import ensure_dir, project_path

LOGGER = get_logger(__name__)
SEED = 42


def _ids(prefix: str, count: int) -> list[str]:
    return [f"{prefix}-{i:06d}" for i in range(1, count + 1)]


def generate_enterprise_data() -> dict[str, pd.DataFrame]:
    """Generate deterministic synthetic enterprise datasets."""
    rng = np.random.default_rng(SEED)
    out = ensure_dir(project_path("data/raw"))
    departments = pd.DataFrame(
        {
            "department_id": ["D-FIN", "D-SUP", "D-SAL", "D-OPS", "D-AIP"],
            "department_name": ["Finance", "Support", "Sales", "Operations", "AI Platform"],
            "data_domain": ["financial", "customer_support", "sales", "operational", "governance"],
        }
    )
    customers = pd.DataFrame(
        {
            "customer_id": _ids("CUST", 5000),
            "account_id": rng.choice(_ids("ACCT", 6000), 5000),
            "customer_name": [f"Synthetic Customer {i}" for i in range(1, 5001)],
            "fake_email": [f"customer{i}@synthetic.example" for i in range(1, 5001)],
            "fake_phone": [f"555-01{i % 100:02d}-{i % 10000:04d}" for i in range(1, 5001)],
            "fake_ssn": [f"000-12-{i % 10000:04d}" for i in range(1, 5001)],
            "fake_address": [f"City {i % 50}, ST" for i in range(1, 5001)],
            "customer_segment": rng.choice(["enterprise", "mid_market", "small_business"], 5000, p=[0.2, 0.45, 0.35]),
            "churn_risk_score": rng.uniform(0, 1, 5000).round(3),
            "fraud_risk_score": rng.uniform(0, 1, 5000).round(3),
            "created_at": pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, 5000), unit="D"),
        }
    )
    accounts = pd.DataFrame(
        {
            "account_id": _ids("ACCT", 6000),
            "account_name": [f"Synthetic Account {i}" for i in range(1, 6001)],
            "region": rng.choice(["NA", "EMEA", "APAC", "LATAM"], 6000),
            "account_status": rng.choice(["active", "inactive", "watchlist"], 6000, p=[0.82, 0.13, 0.05]),
            "fake_account_number": [f"99887766{i % 10000:04d}" for i in range(1, 6001)],
            "owner_department": rng.choice(departments["department_name"], 6000),
        }
    )
    invoices = pd.DataFrame(
        {
            "invoice_id": _ids("INV", 30000),
            "account_id": rng.choice(accounts["account_id"], 30000),
            "invoice_amount": rng.gamma(2.2, 850, 30000).round(2),
            "currency": "USD",
            "status": rng.choice(["issued", "paid", "overdue", "void"], 30000, p=[0.25, 0.58, 0.14, 0.03]),
            "created_at": pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, 30000), unit="D"),
        }
    )
    payments = pd.DataFrame(
        {
            "payment_id": _ids("PAY", 35000),
            "invoice_id": rng.choice(invoices["invoice_id"], 35000),
            "payment_amount": rng.gamma(2.0, 760, 35000).round(2),
            "payment_status": rng.choice(["succeeded", "failed", "pending"], 35000, p=[0.84, 0.1, 0.06]),
            "fake_payment_token": [f"tok_synth_{i:08d}" for i in range(1, 35001)],
            "created_at": pd.Timestamp("2025-01-01") + pd.to_timedelta(rng.integers(0, 365, 35000), unit="D"),
        }
    )
    refunds = pd.DataFrame(
        {
            "refund_id": _ids("REF", 2500),
            "payment_id": rng.choice(payments["payment_id"], 2500),
            "refund_amount": rng.gamma(1.8, 240, 2500).round(2),
            "refund_reason": rng.choice(["duplicate", "service_credit", "billing_error"], 2500),
        }
    )
    support_tickets = pd.DataFrame(
        {
            "ticket_id": _ids("TIC", 15000),
            "customer_id": rng.choice(customers["customer_id"], 15000),
            "department": "Support",
            "priority": rng.choice(["low", "medium", "high", "critical"], 15000, p=[0.35, 0.4, 0.2, 0.05]),
            "support_case_notes": [f"Synthetic support note {i}; no real personal data." for i in range(1, 15001)],
            "status": rng.choice(["open", "resolved", "escalated"], 15000, p=[0.25, 0.65, 0.1]),
        }
    )
    opportunities = pd.DataFrame(
        {
            "opportunity_id": _ids("OPP", 10000),
            "account_id": rng.choice(accounts["account_id"], 10000),
            "stage": rng.choice(["prospecting", "proposal", "closed_won", "closed_lost"], 10000, p=[0.3, 0.25, 0.25, 0.2]),
            "amount": rng.gamma(2.0, 1200, 10000).round(2),
            "owner_department": "Sales",
        }
    )
    employees = pd.DataFrame(
        {
            "employee_id": _ids("EMP", 500),
            "department": rng.choice(departments["department_name"], 500),
            "role": rng.choice(["analyst", "manager", "engineer", "executive"], 500),
            "fake_email": [f"employee{i}@synthetic.example" for i in range(1, 501)],
            "salary_band": rng.choice(["B1", "B2", "B3", "B4", "B5"], 500),
        }
    )
    metrics_catalog = pd.DataFrame(
        {
            "metric_name": ["net_revenue", "payment_success_rate", "support_sla_rate", "pipeline_value"],
            "certification_status": ["certified", "certified", "certified", "draft"],
            "owner_department": ["Finance", "Finance", "Support", "Sales"],
            "freshness_status": ["fresh", "fresh", "fresh", "stale"],
        }
    )
    documents = pd.DataFrame(
        {
            "document_id": _ids("DOC", 1000),
            "document_type": rng.choice(["policy", "contract", "procedure", "metric_definition"], 1000),
            "department": rng.choice(departments["department_name"], 1000),
            "confidentiality_level": rng.choice(["internal", "confidential", "restricted"], 1000, p=[0.5, 0.35, 0.15]),
            "document_text": [f"Synthetic document text {i} for governance demo." for i in range(1, 1001)],
        }
    )
    frames = {
        "customers": customers,
        "accounts": accounts,
        "invoices": invoices,
        "payments": payments,
        "refunds": refunds,
        "support_tickets": support_tickets,
        "sales_opportunities": opportunities,
        "employees": employees,
        "departments": departments,
        "metrics_catalog": metrics_catalog,
        "documents": documents,
    }
    for name, frame in frames.items():
        frame.to_csv(out / f"{name}.csv", index=False)
    LOGGER.info("generated synthetic enterprise data")
    return frames


def main() -> None:
    generate_enterprise_data()


if __name__ == "__main__":
    main()
