from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base
if TYPE_CHECKING:
    from app.models.transactions import Transaction

class FraudResult(Base):
    __tablename__ = "fraud_results"

    __table_args__ = (
        CheckConstraint(
            "risk_score >= 0 AND risk_score <= 100",
            name="check_risk_score_range",
        ),
    )
    fraud_result_id: Mapped[int] = mapped_column(primary_key=True)
    transaction_id: Mapped[int] = mapped_column(
        ForeignKey("transactions.transaction_id"),
        unique=True
    )
    transaction: Mapped["Transaction"] = relationship(back_populates="fraud_result")
    risk_score: Mapped[int]
    status: Mapped[str] = mapped_column(String(50))
    analyzed_at: Mapped[datetime]