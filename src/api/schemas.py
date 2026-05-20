from __future__ import annotations

from pydantic import BaseModel


class EvaluateRequest(BaseModel):
    user_role: str
    department: str
    purpose: str
    requested_dataset: str
    requested_columns: str
    requested_grain: str = "row"
    query_text: str
    prompt_text: str
    business_justification: str = ""
    request_id: str = "REQ-API"
    request_type: str = "api_request"
