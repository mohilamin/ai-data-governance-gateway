from __future__ import annotations


def explain_decision(decision: dict) -> str:
    return f"{decision['decision']}: {decision['decision_reason']}"
