from __future__ import annotations
import uuid
from datetime import datetime
from decimal import Decimal
from sqlalchemy import DateTime, ForeignKey, Numeric, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base


from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .booking import Booking
    from .discount import Discount

class BookingPriceDetail(Base):
    __tablename__ = "booking_price_details"

    bpd_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    bpd_booking: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("bookings.booking_id"), nullable=False)
    bpd_policy: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("discounts.policy_id"))
    bpd_description: Mapped[str | None] = mapped_column(String(255))
    bpd_adjustment_type: Mapped[str | None] = mapped_column(String(30))
    bpd_adjustment_value: Mapped[Decimal | None] = mapped_column(Numeric(12, 2))
    bpd_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    bpd_created_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    booking: Mapped["Booking"] = relationship(back_populates="price_details")
    policy: Mapped["Discount | None"] = relationship()
