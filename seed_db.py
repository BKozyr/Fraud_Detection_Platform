from datetime import datetime, timezone
from app.db.database import SessionLocal
from app.models.bank import Bank
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionStatus


with SessionLocal() as db:
    bank = Bank(
        bank_name= "PKO",
        bank_type= "private",
        country= "PL",
        created_at= datetime.now(timezone.utc)
        )

    db.add(bank)
    db.commit()
    db.refresh(bank)

    print(f"Utworzona bank, id banku: {bank.bank_id}")

    transaction = Transaction(
                    bank_id=bank.bank_id,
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
    db.add(transaction)
    db.commit()

    print(f"Utworzona tranzakcje, id tranzakcji: {transaction.transaction_id}")
