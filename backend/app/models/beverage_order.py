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
    from .booking import Booking
    from .beverage_order_detail import BeverageOrderDetail


class BeverageOrder(Base):
    __tablename__ = "beverage_orders"

    beverage_order_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    bo_booking: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("bookings.booking_id"),
        nullable=False
    )
    bo_code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    bo_total_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    bo_status: Mapped[str] = mapped_column(String(30), nullable=False)
    bo_note: Mapped[str | None] = mapped_column(Text)
    bo_created_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    bo_served_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    booking: Mapped["Booking"] = relationship(
        back_populates="beverage_orders"
    )

    details: Mapped[list["BeverageOrderDetail"]] = relationship(
        back_populates="order",
        cascade="all, delete-orphan"
    )