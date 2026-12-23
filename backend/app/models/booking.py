from __future__ import annotations
import uuid
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import DateTime, ForeignKey, Index, Numeric, String, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .user import User
    from .room import Room
    from .booking_price_detail import BookingPriceDetail
    from .booking_history import BookingHistory
    from .payment import Payment
    from .beverage_order import BeverageOrder

class Booking(Base):
    __tablename__ = "bookings"
    __table_args__ = (
        Index("ix_booking_room_time", "booking_room", "booking_start_at", "booking_end_at"),
        Index("ix_booking_user_created", "booking_user", "booking_created_at"),
    )

    booking_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    booking_user: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.user_id"), nullable=False)
    booking_room: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("rooms.room_id"), nullable=False)
    booking_code: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    booking_start_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    booking_end_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    booking_total_hours: Mapped[Decimal] = mapped_column(Numeric(6, 2), nullable=False)
    booking_unit_price: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    booking_room_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    booking_discount: Mapped[Decimal] = mapped_column(Numeric(15, 2), default=0)
    booking_total_amount: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    booking_note: Mapped[str | None] = mapped_column(Text)
    booking_status: Mapped[str] = mapped_column(String(30), nullable=False)
    booking_created_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    booking_updated_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    user: Mapped["User"] = relationship(back_populates="bookings")
    room: Mapped["Room"] = relationship(back_populates="bookings")
    price_details: Mapped[list["BookingPriceDetail"]] = relationship(back_populates="booking", cascade="all, delete-orphan")
    histories: Mapped[list["BookingHistory"]] = relationship(back_populates="booking", cascade="all, delete-orphan")
    payments: Mapped[list["Payment"]] = relationship(back_populates="booking")
    beverage_orders: Mapped[list["BeverageOrder"]] = relationship(back_populates="booking")
