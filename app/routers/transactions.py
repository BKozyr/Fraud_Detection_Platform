from fastapi import APIRouter, Depends, Query, status, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.transaction import TransactionCreate, TransactionDetailsResponse, TransactionResponse, TransactionStatus
from app.services import transaction_service


router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
    )

@router.post(
    path = "/",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED
    )
def create_transaction(transaction_in: TransactionCreate, db: Session = Depends(get_db)):

    create_db_transaction = transaction_service.create_transaction(db, transaction_in)

    return TransactionResponse(
        transaction_id=create_db_transaction.transaction_id,
        status = TransactionStatus.QUEUED
    )

@router.get(
        "/",
        response_model = list[TransactionDetailsResponse],
        status_code=status.HTTP_200_OK
        )
def read_transactions(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, lt=1000),
    db: Session = Depends(get_db)
):
    transaction = transaction_service.get_transactions(db, skip, limit)

    return transaction

@router.get(
    "/{transaction_id}",
    response_model=TransactionDetailsResponse,
    status_code= status.HTTP_200_OK
)
def get_transaction(
    transaction_id: int,
    db:Session = Depends(get_db)
    ):
    transaction = transaction_service.get_transaction(db, transaction_id)

    if transaction is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Transaction {transaction_id} not found")

    return transaction

