from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.fraud_result import FraudResultResponse
from app.services import fraud_service


router = APIRouter(
    prefix="/fraud-result",
    tags=["Fraud-Result"]
)

@router.get(
    "/{transaction_id}",
    response_model= FraudResultResponse,
    status_code=status.HTTP_200_OK
)
def get_fraud_result(
    transaction_id: int,
    db:Session = Depends(get_db),
) -> FraudResultResponse | None:
    fraud_result = fraud_service.get_fraud_result(db, transaction_id)

    if fraud_result is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Fraud result for transaction {transaction_id} not found."
    )

    return fraud_result