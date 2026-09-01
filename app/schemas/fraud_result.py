from datetime import datetime

from pydantic import BaseModel, Field

from app.schemas.transaction import TransactionStatus


class FraudResultCreate(BaseModel):
    transaction_id: int
    risk_score: int = Field(ge=0, le=100)
    status: TransactionStatus


class FraudResultResponse(BaseModel):
    fraud_result_id: int
    transaction_id: int
    risk_score: int = Field(ge=0, le=100)
    status: TransactionStatus
    analyzed_at: datetime = Field(default_factory=datetime.now())

