from fastapi.testclient import TestClient
import pytest
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import sessionmaker
from app.db.database import Base
from app.main import app
from app.db.database import get_db
from app.models.bank import Bank
from datetime import datetime, timezone

from app.schemas.transaction import TransactionDetailsResponse, TransactionStatus

@pytest.fixture
def db_session_factory():
    return SessionLocal

@pytest.fixture
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    yield TestClient(app)

    app.dependency_overrides.clear()


engine = create_engine(
    "sqlite:///:memory:",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
SessionLocal = sessionmaker(autocommit = False, autoflush=False, bind=engine)

@pytest.fixture
def db_session():
    db = SessionLocal()
    Base.metadata.create_all(bind=engine)
    try:
        yield db
    finally:
        Base.metadata.drop_all(bind=engine)
        db.close()

@pytest.fixture
def bank(db_session):
    test_bank = Bank(
        bank_name="AliorBank",
        bank_type="commercial",
        country="Poland",
    )
    db_session.add(test_bank)
    db_session.commit()
    db_session.refresh(test_bank)

    yield test_bank


from app.models.transaction import Transaction

@pytest.fixture
def transaction(db_session, bank):
    test_trx = Transaction(
        bank_id=bank.bank_id,
        sender_account_id=1001,
        receiver_account_id=2001,
        transaction_amount=150.50,
        account_balance=1000,
        currency="USD",
        transaction_date=datetime(2026, 8, 11, 15, 30, 0, tzinfo=timezone.utc),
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
    )
    db_session.add(test_trx)
    db_session.commit()
    db_session.refresh(test_trx)

    yield test_trx

@pytest.fixture
def dummy_transaction():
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
    return dummy