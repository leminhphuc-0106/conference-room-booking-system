from __future__ import annotations
import uuid
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import DateTime, ForeignKey, Numeric, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .payment import Payment

class PaymentRefund(Base):
    __tablename__ = "payment_refunds"

    refund_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    refund_payment: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("payments.payment_id"), nullable=False)
    refund_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    refund_reason: Mapped[str | None] = mapped_column(Text)
    refund_transaction_code: Mapped[str | None] = mapped_column(String(150))
    refund_status: Mapped[str] = mapped_column(String(30), nullable=False)
    refund_created_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    payment: Mapped["Payment"] = relationship(back_populates="refunds")
