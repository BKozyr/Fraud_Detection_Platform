from app.schemas.transaction import TransactionCreate
from app.models.transaction import Transaction
from datetime import datetime
from decimal import Decimal

from app.models.bank import Bank
from app.models.transaction import Transaction
from app.models.fraud_result import FraudResult

data = TransactionCreate(
    bank_id=1,
    sender_account_id=10,
    receiver_account_id=20,
    transaction_amount=Decimal("100.00"),
    transaction_date=datetime.now(),
    transaction_type="transfer",
    country_from="PL",
    country_to="DE",
    device_id="iphone123",
    merchant_id="shop123",
    ip_address="127.0.0.1",
    currency="PLN",
    account_balance=Decimal("500"),
    channel="mobile",
    customer_age=30,
    customer_occupation="engineer",
    transaction_duration=3.5,
    login_attempts=0
)


transaction = Transaction(**data.model_dump())

print(transaction)