from __future__ import annotations


def is_uncertified_metric_request(query_text: str, prompt_text: str) -> bool:
    text = f"{query_text} {prompt_text}".lower()
    return "draft" in text or "pipeline_value" in text or "not certified" in text
