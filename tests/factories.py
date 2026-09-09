
def transaction_payload(bank_id: int) -> dict:
    payload = {
            "bank_id": bank_id,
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
        }

    return payload

def non_valid_transaction_payload(bank_id: int) -> dict:
    payload = {
            "bank_id": bank_id,
            "sender_account_id": 1001,
            "receiver_account_id": 2001,
            "transaction_amount": -150.50,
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
        }

    return payload