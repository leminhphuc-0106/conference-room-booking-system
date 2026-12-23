from __future__ import annotations
import uuid
from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base


from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .booking import Booking
class BookingHistory(Base):
    __tablename__ = "booking_histories"

    bh_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    bh_booking: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("bookings.booking_id"), nullable=False)
    bh_old_status: Mapped[str | None] = mapped_column(String(30))
    bh_new_status: Mapped[str | None] = mapped_column(String(30))
    bh_note: Mapped[str | None] = mapped_column(Text)
    bh_created_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    booking: Mapped["Booking"] = relationship(back_populates="histories")
