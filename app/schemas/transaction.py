from datetime import datetime
from decimal import Decimal
from enum import Enum
from pydantic import BaseModel, ConfigDict, Field


class TransactionCreate(BaseModel):
    bank_id: int
    sender_account_id: int 
    receiver_account_id: int

    transaction_amount: Decimal = Field(gt=0)
    transaction_date: datetime

    transaction_type: str
    
    country_from: str
    country_to: str
    
    device_id: str
    merchant_id: str
    ip_address: str
    
    currency: str
    
    account_balance: Decimal = Field(ge=0)

    previous_transaction_date: datetime | None = None

    channel: str

    customer_age: int = Field(gt=0, le=130)
    customer_occupation: str

    transaction_duration: float = Field(gt=0)
    login_attempts: int = Field(ge=0)

    status: TransactionStatus = TransactionStatus.QUEUED


class TransactionStatus(str, Enum):
    QUEUED = "queued"
    PROCESSING = "processing"
    SAFE = "safe"
    SUSPICIOUS = "suspicious"
    FAILED = "failed"

class TransactionDetailsResponse(BaseModel):
    transaction_id: int
    bank_id: int

    status: TransactionStatus = TransactionStatus.QUEUED

    sender_account_id: int 
    receiver_account_id: int

    transaction_amount: Decimal = Field(gt=0)
    transaction_date: datetime

    transaction_type: str
    
    country_from: str
    country_to: str
    
    device_id: str
    merchant_id: str
    ip_address: str
    
    currency: str
    
    account_balance: Decimal = Field(ge=0)

    previous_transaction_date: datetime | None = None

    channel: str

    customer_age: int = Field(gt=0, le=130)
    customer_occupation: str

    transaction_duration: float = Field(gt=0)
    login_attempts: int = Field(ge=0)
    model_config = ConfigDict(from_attributes=True)
    
class TransactionResponse(BaseModel):
    transaction_id: int
    status: TransactionStatus = TransactionStatus.QUEUED
    model_config = ConfigDict(from_attributes=True)
