from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_application():
    response = client.post(
        "/applications",
        json={
            "amount": 1000000,
            "monthly_income": 4000000,
            "employment_months": 24,
            "external_score": 800,
            "product": "PHONE"
        }
    )

    assert response.status_code == 200
    body = response.json()
    assert body["decision"] == "APPROVED"