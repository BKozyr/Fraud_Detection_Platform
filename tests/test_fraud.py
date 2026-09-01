from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_get_fraud_result():
    action = client.post(
            "/transactions/",
            json={
                "bank_id": 1,
                "sender_account_id": 1001,
                "receiver_account_id": 2001,
                "transaction_amount": 150.50,
                "account_balance": 1000,
                "currency": "USD",
                "transaction_date": "2026-08-11T15:30:00Z",
                "previous_transaction_date": None,
                "transaction_type": "Debit",
                "channel": "Online",
                "country_from": "US",
                "country_to": "US",
                "device_id": "device-123",
                "merchant_id": "merchant-456",
                "ip_address": "192.168.1.10",
                "customer_age": 30,
                "customer_occupation": "Engineer",
                "transaction_duration": 5.2,
                "login_attempts": 0,
            },
        )
    
    assert action.status_code == 201
    action_data = action.json()
    transaction_id = action_data["transaction_id"]

    response = client.get(f"/fraud-result/{transaction_id}")

    assert response.status_code == 200
    

def test_get_fraud_result_not_found():
    response = client.get("/fraud-result/153535131535135")
    
    assert response.status_code == 404
    