from __future__ import annotations
import uuid
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import DateTime, ForeignKey, Numeric, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .booking import Booking
    from .payment_refund import PaymentRefund

class Payment(Base):
    __tablename__ = "payments"

    payment_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    payment_booking: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("bookings.booking_id"), nullable=False)
    payment_method: Mapped[str] = mapped_column(String(50), nullable=False)
    payment_transaction_code: Mapped[str | None] = mapped_column(String(150))
    payment_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    payment_status: Mapped[str] = mapped_column(String(30), nullable=False)
    payment_paid_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    payment_created_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    booking: Mapped["Booking"] = relationship(back_populates="payments")
    refunds: Mapped[list["PaymentRefund"]] = relationship(back_populates="payment", cascade="all, delete-orphan")
