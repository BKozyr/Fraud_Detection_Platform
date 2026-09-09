from fastapi.testclient import TestClient

from app.main import app
from tests.factories import transaction_payload


def test_get_fraud_result(client, bank):
    action = client.post(
            "/transactions/",
            json=transaction_payload(bank.bank_id),
        )
    
    assert action.status_code == 201
    action_data = action.json()
    transaction_id = action_data["transaction_id"]

    response = client.get(f"/fraud-result/{transaction_id}")

    assert response.status_code == 200
    

def test_get_fraud_result_not_found(client):
    response = client.get("/fraud-result/153535131535135")
    
    assert response.status_code == 404
    