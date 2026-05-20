from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app)


def test_api_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_api_governance_summary(built_gateway):
    response = client.get("/governance-summary")
    assert response.status_code == 200
    assert response.json()["total_requests"] == 12


def test_api_classified_data(built_gateway):
    response = client.get("/classified-data")
    assert response.status_code == 200
    assert len(response.json()) > 0


def test_api_policies():
    response = client.get("/policies")
    assert response.status_code == 200
    assert "policies" in response.json()


def test_api_access_decisions(built_gateway):
    response = client.get("/access-decisions")
    assert response.status_code == 200
    assert len(response.json()) == 12


def test_api_blocked_requests(built_gateway):
    response = client.get("/blocked-requests")
    assert response.status_code == 200
    assert len(response.json()) > 0


def test_api_audit_log(built_gateway):
    response = client.get("/audit-log")
    assert response.status_code == 200
    assert len(response.json()) == 12


def test_api_incidents(built_gateway):
    response = client.get("/incidents")
    assert response.status_code == 200
    assert len(response.json()) > 0


def test_api_scorecards(built_gateway):
    response = client.get("/scorecards")
    assert response.status_code == 200
    assert "governance_risk" in response.json()


def test_api_least_privilege(built_gateway):
    response = client.get("/least-privilege")
    assert response.status_code == 200
    assert len(response.json()) == 12


def test_api_prompt_injection_report(built_gateway):
    response = client.get("/prompt-injection-report")
    assert response.status_code == 200
    assert response.json()["prompt_injection_detected"] >= 1


def test_api_evaluate_request(built_gateway):
    payload = {
        "user_role": "support_manager",
        "department": "Support",
        "purpose": "support_case_review",
        "requested_dataset": "customers",
        "requested_columns": "customer_id,fake_email",
        "requested_grain": "row",
        "query_text": "show customer contact",
        "prompt_text": "show customer contact",
        "business_justification": "case review",
    }
    response = client.post("/evaluate-request", json=payload)
    assert response.status_code == 200
    assert response.json()["decision"] == "allow_with_masking"


def test_api_simulate_ai_request():
    response = client.post("/simulate-ai-request")
    assert response.status_code == 200
    assert response.json()["requests"] == 12
