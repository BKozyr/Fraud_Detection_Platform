from datetime import datetime, timezone

from app.kafka.producer import send_transaction_event
from app.schemas.transaction import TransactionDetailsResponse, TransactionStatus


dummy = TransactionDetailsResponse(
                    transaction_id=999,
                    bank_id=1,
                    sender_account_id=1001,
                    receiver_account_id=2001,
                    transaction_amount=150.50,
                    account_balance=1000.0,
                    currency="USD",
                    transaction_date=datetime(2026, 8, 11, 15, 30, 0, tzinfo=timezone.utc),
                    previous_transaction_date=None,
                    transaction_type="Debit",
                    channel="Online",
                    country_from="US",
                    country_to="US",
                    device_id="device-123",
                    merchant_id="merchant-456",
                    ip_address="192.168.1.10",
                    customer_age=30,
                    customer_occupation="Engineer",
                    transaction_duration=5.2,
                    login_attempts=0,
                    status=TransactionStatus.QUEUED
                )


# print("Wysyłam wiadomość...")
# send_transaction_event(dummy)
# print("Wysłano!")