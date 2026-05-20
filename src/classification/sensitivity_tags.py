from __future__ import annotations


def classify_column(column_name: str) -> tuple[str, str]:
    name = column_name.lower()
    if any(token in name for token in ["ssn", "payment_token", "account_number", "salary"]):
        return "highly_restricted", "pii" if "salary" not in name else "employee"
    if any(token in name for token in ["email", "phone", "address", "notes"]):
        return "restricted", "pii" if "notes" not in name else "customer"
    if any(token in name for token in ["amount", "risk_score"]):
        return "confidential", "financial"
    if any(token in name for token in ["status", "department", "segment", "priority"]):
        return "internal", "operational"
    return "public", "non_sensitive"
