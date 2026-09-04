from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING, Optional

from sqlalchemy import CheckConstraint, Numeric, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base

from app.models.bank import Bank
from app.models.fraud_result import FraudResult
from app.schemas.transaction import TransactionStatus


class Transaction(Base):
    __tablename__ = "transactions"

    __table_args__ = (
        CheckConstraint(
            "transaction_amount > 0",
            name="check_transaction_amount_positive",
        ),
    )

    transaction_id: Mapped[int] = mapped_column(primary_key=True)

    bank_id: Mapped[int] = mapped_column(
        ForeignKey("banks.bank_id")
    )
    bank: Mapped["Bank"] = relationship(back_populates="transactions")

    sender_account_id: Mapped[int]
    receiver_account_id: Mapped[int]

    transaction_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2)
    )
    account_balance: Mapped[Decimal] = mapped_column(
        Numeric(12, 2)
    )
    currency: Mapped[str] = mapped_column(String(3))

    transaction_date: Mapped[datetime]
    previous_transaction_date: Mapped[Optional[datetime]]

    transaction_type: Mapped[str] = mapped_column(String(50))
    channel: Mapped[str] = mapped_column(String(50))

    country_from: Mapped[str] = mapped_column(String(2))
    country_to: Mapped[str] = mapped_column(String(2))

    device_id: Mapped[str] = mapped_column(String(100))
    merchant_id: Mapped[str] = mapped_column(String(100))
    ip_address: Mapped[str] = mapped_column(String(45))

    customer_age: Mapped[int]
    customer_occupation: Mapped[str] = mapped_column(String(100))

    transaction_duration: Mapped[float]
    login_attempts: Mapped[int]

    status: Mapped[str] = mapped_column(String(20), default=TransactionStatus.QUEUED.value())

    fraud_result: Mapped[Optional["FraudResult"]] = relationship(
        back_populates="transaction"
    )