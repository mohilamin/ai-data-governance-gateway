from __future__ import annotations

import re


def mask_value(column: str, value: object) -> object:
    text = str(value)
    if "email" in column:
        domain = text.split("@")[-1] if "@" in text else "example"
        return f"m***@{domain}"
    if "phone" in column:
        return f"***-***-{text[-4:]}"
    if "ssn" in column:
        return f"***-**-{text[-4:]}"
    if "account_number" in column:
        return f"****{text[-4:]}"
    if "payment_token" in column:
        return "tok_****"
    if "address" in column:
        return text.split(",")[-1].strip() if "," in text else "masked location"
    if "salary_band" in column:
        return text
    if "notes" in column:
        return re.sub(r"\b\d{3}-\d{2}-\d{4}\b", "***-**-****", text)
    return value


def mask_frame(frame, masked_columns: list[str]):
    output = frame.copy()
    for column in masked_columns:
        if column in output.columns:
            output[column] = output[column].map(lambda value: mask_value(column, value))
    return output
