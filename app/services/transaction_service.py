from typing import List

from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionCreate

def create_transaction(
    db: Session, 
    transaction_data: TransactionCreate
) -> Transaction:
    
    db_transaction = Transaction(**transaction_data.model_dump())
    
    db.add(db_transaction)
    db.commit()
    db.refresh(db_transaction)
    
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