from typing import List

from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.fraud_result import FraudResult
from app.models.transaction import Transaction
from app.schemas.fraud_result import FraudResultResponse
from app.schemas.transaction import TransactionCreate, TransactionDetailsResponse
from app.services import fraud_service

from app.kafka import producer

def create_transaction(
    db: Session, 
    transaction_data: TransactionCreate
) -> Transaction:
    
    db_transaction = Transaction(**transaction_data.model_dump())
    
    try:
        db.add(db_transaction)
        db.commit()
        db.refresh(db_transaction)

    except Exception:
        db.rollback()
        raise

    transaction_for_kafka = TransactionDetailsResponse.model_validate(db_transaction)
    
    producer.send_transaction_event(transaction_for_kafka)
    
    return db_transaction

def get_transactions(
        db: Session,
        skip: int = 0,
        limit: int = 100
        ) -> List[Transaction]:
    
    statement = select(Transaction).offset(skip).limit(limit)

    result = db.execute(statement)

    return result.scalars().all()

def get_transaction(
        db: Session,
        transaction_id: int
) -> Transaction | None:
    statement = select(Transaction).where(Transaction.transaction_id == transaction_id)

    result = db.execute(statement)

    return result.scalar_one_or_none()

