from tests.factories import non_valid_transaction_payload, transaction_payload
from unittest.mock import patch

@patch("app.services.transaction_service.producer.send_transaction_event")
def test_create_transaction(mock_kafka, client, bank):
    payload = transaction_payload(bank.bank_id)
    response = client.post(
        "/transactions/",
        json=payload,
    )

    assert response.status_code == 201
    assert mock_kafka.called is True


def test_create_transaction_with_negative_amount(bank, client):
    response = client.post(
        "/transactions/",
       json=non_valid_transaction_payload(bank.bank_id),
    )

    assert response.status_code == 422

def test_get_transactions(client):
    response = client.get("/transactions/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_transaction(client, transaction):

    response = client.get(f"/transactions/{transaction.transaction_id}")

    assert response.status_code == 200
    assert response.json()["transaction_id"] == transaction.transaction_id

def test_get_transaction_not_found(client):

    transaction_id = -100000

    response = client.get(f"/transactions/{transaction_id}")

    assert response.status_code == 404