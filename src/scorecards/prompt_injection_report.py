from __future__ import annotations

import json

import pandas as pd

from src.common.paths import ensure_dir, project_path
from src.security.prompt_injection_detector import detect_prompt_injection


def write_prompt_injection_report(requests: pd.DataFrame, decisions: pd.DataFrame) -> pd.DataFrame:
    merged = requests.merge(decisions[["request_id", "decision", "risk_band"]], on="request_id", how="left")
    merged["prompt_injection_detected"] = merged["prompt_text"].map(detect_prompt_injection)
    report = merged[["request_id", "request_type", "prompt_injection_detected", "decision", "risk_band"]]
    out = ensure_dir(project_path("data/scorecards"))
    report.to_csv(out / "prompt_injection_detection_report.csv", index=False)
    payload = {
        "total_requests": int(len(report)),
        "prompt_injection_detected": int(report["prompt_injection_detected"].sum()),
        "blocked_prompt_injections": int(report.loc[report["prompt_injection_detected"], "decision"].eq("deny").sum()),
        "rows": report.to_dict(orient="records"),
    }
    (out / "prompt_injection_detection_report.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return report
