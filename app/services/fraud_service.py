from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.fraud_result import FraudResult
from app.models.transaction import Transaction
from app.schemas.transaction import TransactionStatus


def analyze_transaction(transaction: Transaction) -> FraudResult:
    if transaction.transaction_amount > 10000:
        risk_score = 80
    else:
        risk_score = 10

    if risk_score > 50:
        status = TransactionStatus.SUSPICIOUS
    else:
        status= TransactionStatus.SAFE

    fraud_result = FraudResult(
        status = status,
        risk_score = risk_score,
        transaction_id = transaction.transaction_id,
        analyzed_at = datetime.now(timezone.utc)
    )

    return fraud_result

def get_fraud_result(
        db:Session,
        transaction_id: int
) -> FraudResult | None:
    statement = select(FraudResult).where(FraudResult.transaction_id == transaction_id)
    result = db.execute(statement)

    return result.scalar_one_or_none()


# def create_fraud_result(
#         db: Session,
#         transaction: Transaction
# ) -> FraudResult:
#     fraud_result = analyze_transaction(transaction)
#     db.add(fraud_result)
#     db.commit()
#     db.refresh(fraud_result)

#     return fraud_result
