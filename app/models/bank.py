from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING, Optional, List
from sqlalchemy.sql import func
from sqlalchemy import CheckConstraint, Numeric, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base

if TYPE_CHECKING:
    from app.models.transactions import Transaction

class Bank(Base):
    __tablename__ = "banks"

    bank_id: Mapped[int] = mapped_column(primary_key=True)
    bank_name: Mapped[str]
    bank_type: Mapped[str] = mapped_column(String(50))
    country: Mapped[str] = mapped_column(String(2))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    transactions: Mapped[List["Transaction"]] = relationship(back_populates="bank")

    
