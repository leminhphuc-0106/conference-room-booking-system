from __future__ import annotations
import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import TYPE_CHECKING
from sqlalchemy import Date, DateTime, ForeignKey, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .room_type import RoomType

class RoomPrice(Base):
    __tablename__ = "room_prices"

    rp_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    rp_room_type: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("room_types.room_type_id"), nullable=False)
    rp_price: Mapped[Decimal] = mapped_column(Numeric(15, 2), nullable=False)
    rp_effective_from: Mapped[date] = mapped_column(Date, nullable=False)
    rp_effective_to: Mapped[date | None] = mapped_column(Date)
    rp_created_at: Mapped[datetime | None] = mapped_column(DateTime)

    room_type: Mapped["RoomType"] = relationship(back_populates="prices")
