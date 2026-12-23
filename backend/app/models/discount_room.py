from __future__ import annotations
import uuid
from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base

if TYPE_CHECKING:
    from .discount import Discount
    from .room import Room

class DiscountRoom(Base):
    __tablename__ = "discount_rooms"

    policy_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("discounts.policy_id"), primary_key=True)
    room_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("rooms.room_id"), primary_key=True)

    discount: Mapped["Discount"] = relationship(back_populates="rooms")
    room: Mapped["Room"] = relationship(back_populates="discounts")
