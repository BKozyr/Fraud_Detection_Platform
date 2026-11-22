
from contextlib import contextmanager
from datetime import datetime, timezone
from unittest.mock import Mock

import pytest
from sqlalchemy.exc import SQLAlchemyError

from app.models.transaction import Transaction
from app.models.fraud_result import FraudResult
from app.schemas.transaction import TransactionStatus
from app.worker import processor


@pytest.fixture
def processor_db(db_session, monkeypatch):
    # Wykorzystujemy istniejącą testową sesję SQLite.
    # Zachowujemy zachowanie zamykania sesji przez procesor.

    @contextmanager
    def test_session():
        try:
            yield db_session
        finally:
            db_session.close()

    monkeypatch.setattr(processor, "SessionLocal", test_session)

    return db_session


def test_process_transaction_success(
    transaction, processor_db, monkeypatch
):
    # Symulujemy poprawną analizę
    def fake_analyze_transaction(transaction):
        return FraudResult(
            transaction_id=transaction.transaction_id,
            risk_score=10,
            status=TransactionStatus.SAFE,
            analyzed_at=datetime.now(timezone.utc)
        )

    monkeypatch.setattr(
        processor,
        "analyze_transaction",
        fake_analyze_transaction
    )

    transaction_id = transaction.transaction_id

    processor.process_transaction(transaction_id)

    # Sprawdzamy zapisany status transakcji
    saved_transaction = processor_db.get(Transaction, transaction_id)

    assert saved_transaction.status == TransactionStatus.SAFE.value

    # Sprawdzamy zapisany wynik analizy
    result = processor_db.query(FraudResult).filter_by(
        transaction_id=transaction_id
    ).one_or_none()

    assert result is not None
    assert result.risk_score == 10
    assert result.status == TransactionStatus.SAFE.value


def test_process_transaction_suspicious(
    transaction, processor_db, monkeypatch
):
    # Symulujemy wykrycie podejrzanej transakcji
    def fake_analyze_transaction(transaction):
        return FraudResult(
            transaction_id=transaction.transaction_id,
            risk_score=85,
            status=TransactionStatus.SUSPICIOUS,
            analyzed_at=datetime.now(timezone.utc)
        )

    monkeypatch.setattr(
        processor,
        "analyze_transaction",
        fake_analyze_transaction
    )

    transaction_id = transaction.transaction_id

    processor.process_transaction(transaction_id)

    saved_transaction = processor_db.get(Transaction, transaction_id)

    assert saved_transaction.status == TransactionStatus.SUSPICIOUS.value

    result = processor_db.query(FraudResult).filter_by(
        transaction_id=transaction_id
    ).one_or_none()

    assert result is not None
    assert result.risk_score == 85
    assert result.status == TransactionStatus.SUSPICIOUS.value


def test_process_transaction_analysis_error(
    transaction, processor_db, monkeypatch
):
    # Symulujemy błąd podczas analizy ML
    def fake_analyze_transaction(transaction):
        raise RuntimeError("Model prediction failed")

    monkeypatch.setattr(
        processor,
        "analyze_transaction",
        fake_analyze_transaction
    )

    transaction_id = transaction.transaction_id

    processor.process_transaction(transaction_id)

    saved_transaction = processor_db.get(Transaction, transaction_id)

    assert saved_transaction.status == TransactionStatus.FAILED.value

    result = processor_db.query(FraudResult).filter_by(
        transaction_id=transaction_id
    ).one_or_none()

    assert result is None


def test_process_transaction_not_found(
    processor_db, monkeypatch
):
    mock_analyze = Mock()

    monkeypatch.setattr(
        processor,
        "analyze_transaction",
        mock_analyze
    )

    with pytest.raises(LookupError):
        processor.process_transaction(999999)

    # Analiza nie powinna zostać uruchomiona
    mock_analyze.assert_not_called()


def test_process_transaction_database_error(
    transaction, processor_db, monkeypatch
):
    # Symulujemy poprawną analizę
    def fake_analyze_transaction(transaction):
        return FraudResult(
            transaction_id=transaction.transaction_id,
            risk_score=10,
            status=TransactionStatus.SAFE,
            analyzed_at=datetime.now(timezone.utc)
        )

    monkeypatch.setattr(
        processor,
        "analyze_transaction",
        fake_analyze_transaction
    )

    # Pierwszy commit (PROCESSING) działa.
    # Drugi commit (zapis FraudResult) rzuca wyjątek.
    original_commit = processor_db.commit
    commit_calls = 0

    def failing_commit():
        nonlocal commit_calls
        commit_calls += 1

        if commit_calls == 2:
            raise SQLAlchemyError("Database unavailable")

        original_commit()

    monkeypatch.setattr(processor_db, "commit", failing_commit)

    transaction_id = transaction.transaction_id

    with pytest.raises(SQLAlchemyError):
        processor.process_transaction(transaction_id)

    # Po błędzie sesja jest zamykana, a niezapisane
    # zmiany zostają wycofane.
    saved_transaction = processor_db.get(Transaction, transaction_id)

    # Pierwszy commit zapisał PROCESSING.
    # Błąd drugiego commita nie może zostać uznany za błąd ML.
    assert saved_transaction.status == TransactionStatus.PROCESSING.value

    result = processor_db.query(FraudResult).filter_by(
        transaction_id=transaction_id
    ).one_or_none()

    assert result is None
